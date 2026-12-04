"""Estimaciones geométricas explícitas o lectura de métricas reales de G-code local."""
import argparse
import math
from pathlib import Path
import re
import sys
from common import cli, load_mesh, mesh_report, positive, write_json

def estimate(mesh,density=1.24,infill=0.2,shell=1.2,flow=8,price=None,power=None,electricity=None,
             support_g=0,purge_g=0,filament_diameter=1.75,margin=5,gap=5):
    r=mesh_report(mesh)
    if r["critical_failures"]: raise ValueError("Geometría inválida o fuera de cama; resolver antes de estimar")
    volume=abs(mesh.volume)
    # Area*shell/2 because surface includes both sides of many thin walls; bound by solid volume.
    shell_volume=min(volume,mesh.area*shell/2)
    printed=shell_volume+(volume-shell_volume)*infill
    base_g=printed/1000*density
    total=base_g+support_g+purge_g
    total_volume=total/density*1000
    hours=total_volume/flow/3600*1.35
    material=total/1000*price if price is not None else None
    energy=hours*power/1000*electricity if power is not None and electricity is not None else None
    e=mesh.extents
    counts=[]
    for x,y in [(e[0],e[1]),(e[1],e[0])]:
        counts.append(max(0,math.floor((256-2*margin+gap)/(x+gap)))*max(0,math.floor((256-2*margin+gap)/(y+gap))))
    return {"method":"geometric_approximation_not_sliced","part_filament_g":base_g,"support_g":support_g,"purge_g":purge_g,
            "support_purge_source":"user_assumptions","total_g":total,"filament_length_m":total_volume/(math.pi*(filament_diameter/2)**2)/1000,
            "time_hours":hours,"time_range_hours":[hours*0.5,hours*2],"material_cost_mxn":material,"electricity_cost_mxn":energy,
            "total_cost_mxn":material+energy if material is not None and energy is not None else None,
            "rectangular_packing_upper_bound":max(counts),"assumptions":{"density_g_cm3":density,"infill":infill,"shell_mm":shell,
            "effective_flow_mm3_s":flow,"overhead_factor":1.35,"xy_margin_mm":margin,"gap_mm":gap},
            "limits":"Sin rutas, aceleraciones, soportes ni cambios AMS calculados. Tiempo orientativo 0.5–2x, no intervalo estadístico. Costos excluyen mano de obra, fallas y depreciación. Verificar colisiones y soportes para acomodo."}

def parse_gcode(path):
    p=Path(path)
    if p.stat().st_size>100*1024*1024: raise ValueError("G-code demasiado grande")
    text=p.read_text(errors="replace")
    result=parse_gcode_text(text)
    result["source"]=str(p.resolve())
    return result

def parse_gcode_text(text):
    patterns={"filament_g":r"^;\s*(?:(?:total\s+)?filament used \[g\]|total filament weight \[g\])\s*[:=]\s*([\d., ]+)",
              "filament_mm":r"^;\s*(?:(?:total\s+)?filament used \[mm\]|total filament length \[mm\])\s*[:=]\s*([\d., ]+)",
              "time_seconds":r";TIME:(\d+)"}
    result={"method":"slicer_gcode_metadata","metrics":{}}
    for key,pat in patterns.items():
        match=re.search(pat,text,re.I|re.M)
        if match:
            values=[float(x) for x in re.findall(r"\d+(?:\.\d+)?",match.group(1))]
            result["metrics"][key]=sum(values)
    for label in ["total estimated time",r"estimated printing time \(normal mode\)","model printing time"]:
        match=re.search(label+r"\s*[:=]\s*((?:\d+\s*[dhms]\s*)+)",text,re.I)
        if match:
            result["metrics"]["time_seconds"]=sum(float(v)*{"d":86400,"h":3600,"m":60,"s":1}[u.lower()] for v,u in re.findall(r"(\d+)\s*([dhms])",match.group(1),re.I))
            result["time_basis"]=label
            break
    if not result["metrics"]: raise ValueError("Cabeceras del laminador no reconocidas; no se inventan métricas")
    result["not_available"]=["support_mass_separate","purge_mass_separate","plate_capacity"]
    return result

def parse_slicer_project(path):
    import zipfile
    p=Path(path)
    if p.stat().st_size>100*1024*1024: raise ValueError("Proyecto mayor a 100 MiB")
    results=[]
    with zipfile.ZipFile(p) as z:
        members=[i for i in z.infolist() if i.filename.startswith("Metadata/") and i.filename.endswith(".gcode")]
        if not members: raise ValueError("3MF sin G-code: puede ser solo geometría, no se inventan estimaciones")
        if sum(i.file_size for i in members)>100*1024*1024: raise ValueError("G-code descomprimido demasiado grande")
        for info in members:
            result=parse_gcode_text(z.read(info).decode(errors="replace"))
            result["archive_member"]=info.filename;results.append(result)
    return {"method":"real_slicer_project_metadata","source":str(p.resolve()),"plates":results,
            "metrics":{key:sum(r["metrics"][key] for r in results) for key in ["time_seconds","filament_g","filament_mm"] if all(key in r["metrics"] for r in results)},
            "not_available":["support_mass_separate","purge_mass_separate"],"sent_to_printer":False}

@cli
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path)
    p.add_argument("--output",required=True)
    mode=p.add_mutually_exclusive_group()
    mode.add_argument("--gcode-metadata",action="store_true")
    mode.add_argument("--slicer-project-metadata",action="store_true",help="Leer G-code dentro de 3MF laminado sin extraer ni ejecutar")
    p.add_argument("--density",type=positive,default=1.24)
    p.add_argument("--infill",type=float,default=0.2)
    p.add_argument("--shell",type=positive,default=1.2)
    p.add_argument("--flow",type=positive,default=8)
    p.add_argument("--price-kg-mxn",type=positive)
    p.add_argument("--power-watts",type=positive)
    p.add_argument("--kwh-mxn",type=positive)
    p.add_argument("--support-g",type=float,default=0)
    p.add_argument("--purge-g",type=float,default=0)
    p.add_argument("--filament-diameter",type=positive,default=1.75)
    a=p.parse_args()
    if not 0<=a.infill<=1 or not all(math.isfinite(v) and v>=0 for v in [a.support_g,a.purge_g]):
        p.error("Infill 0–1; soporte y purga finitos y no negativos")
    if a.gcode_metadata or a.slicer_project_metadata:
        r=parse_gcode(a.input) if a.gcode_metadata else parse_slicer_project(a.input)
        mass=r["metrics"].get("filament_g"); seconds=r["metrics"].get("time_seconds")
        if mass is not None and a.price_kg_mxn is not None: r["material_cost_mxn"]=mass/1000*a.price_kg_mxn
        if seconds is not None and a.power_watts is not None and a.kwh_mxn is not None:
            r["electricity_cost_mxn"]=seconds/3600*a.power_watts/1000*a.kwh_mxn
    else:
        r=estimate(load_mesh(a.input),a.density,a.infill,a.shell,a.flow,a.price_kg_mxn,a.power_watts,a.kwh_mxn,a.support_g,a.purge_g,a.filament_diameter)
    write_json(a.output,r)

if __name__=="__main__":
    sys.exit(main())
