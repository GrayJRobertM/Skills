"""Laminado local opt-in con perfiles completos y comprobación de CLI. No envía a impresora."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile
from common import cli, read_json, write_json, output_available, load_mesh, mesh_report
from detect_tools import probe

def validate_profiles(paths,nozzle,material):
    machine,process,filament=[read_json(p) for p in paths]
    # Check explicit identifying fields, not filename guesses.
    model=machine.get("printer_model","")
    if isinstance(model,list): model=" ".join(model)
    if "P1S" not in model: raise ValueError("El perfil no identifica P1S en printer_model")
    diam=machine.get("nozzle_diameter",[])
    if not isinstance(diam,list): diam=[diam]
    if not diam or any(abs(float(x)-nozzle)>1e-6 for x in diam): raise ValueError("Boquilla no coincide")
    typ=filament.get("filament_type",[])
    if not isinstance(typ,list): typ=[typ]
    if material not in typ: raise ValueError("Material no coincide con filament_type")
    # Overrides must be full expanded settings, never inherited fragments.
    if any(p.get("inherits") or p.get("include") for p in [machine,process,filament]): raise ValueError("Se requieren perfiles completos sin inherits/include")
    machine_name=machine.get("name","")
    for data in [process,filament]:
        allowed=data.get("compatible_printers",[])
        if allowed and machine_name not in allowed: raise ValueError("Perfil incompatible con la máquina seleccionada")
    for data,keys in [(machine,["printable_area","printable_height","gcode_flavor"]),(process,["layer_height","wall_loops"]),(filament,["nozzle_temperature","filament_diameter"])]:
        if any(k not in data for k in keys): raise ValueError(f"Perfil incompleto; requiere {keys}")

@cli
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path,help="STL validado")
    p.add_argument("--executable",type=Path,required=True)
    p.add_argument("--machine",type=Path,required=True)
    p.add_argument("--process",type=Path,required=True)
    p.add_argument("--filament",type=Path,required=True)
    p.add_argument("--nozzle",type=float,required=True)
    p.add_argument("--material",required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    p.add_argument("--confirm-profiles-reviewed",action="store_true",help="Perfiles y G-code de inicio/fin revisados para P1S real")
    a=p.parse_args()
    if not a.confirm_profiles_reviewed: raise ValueError("Revisar perfiles, área de exclusión y G-code de inicio/fin antes de confirmar")
    if a.input.suffix.lower()!=".stl": raise ValueError("Solo STL; no ejecutar proyectos 3MF de origen desconocido")
    report=mesh_report(load_mesh(a.input),margin=5)
    if report["critical_failures"]: raise ValueError("Malla no supera controles críticos")
    validate_profiles([a.machine,a.process,a.filament],a.nozzle,a.material)
    version=probe(a.executable,"--version"); help_result=probe(a.executable,"--help")
    help_text=help_result.get("text","")
    for flag in ["--slice","--load-settings","--load-filaments","--export-3mf"]:
        if flag not in help_text: raise ValueError(f"CLI incompatible o no comprobable: falta {flag}")
    a.output_dir.mkdir(parents=True,exist_ok=False)
    target=(a.output_dir/"laminado.3mf").resolve()
    # Temporary cwd isolates CLI artifacts and logs from other projects.
    args=[str(a.executable.resolve()),"--load-settings",str(a.machine.resolve())+";"+str(a.process.resolve()),
          "--load-filaments",str(a.filament.resolve()),"--slice","0","--export-3mf",str(target),str(a.input.resolve())]
    with tempfile.TemporaryDirectory(prefix="3d-slice-") as tmp:
        if "--datadir" in help_text: args[1:1]=["--datadir",str(Path(tmp)/"settings")]
        if "--arrange" in help_text: args[1:1]=["--arrange","1"]
        run=subprocess.run(args,cwd=tmp,capture_output=True,text=True,timeout=600)
    ok=run.returncode==0 and target.is_file() and target.stat().st_size>0
    write_json(a.output_dir/"slice-report.json",{"status":"passed" if ok else "failed","exit_code":run.returncode,
          "version":version,"command":args,"stdout_tail":run.stdout[-12000:],"stderr_tail":run.stderr[-12000:],
          "sent_to_printer":False,"requires_slicer_review":True})
    if not ok: raise RuntimeError("Laminado falló; consultar reporte")
    print(target)

if __name__=="__main__":
    sys.exit(main())
