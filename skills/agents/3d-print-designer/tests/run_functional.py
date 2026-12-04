"""Pruebas de extremo a extremo con geometría real y negativos; no usa impresora ni red."""
import argparse
from datetime import datetime, timezone
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import time
import traceback

SKILL=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(SKILL/"scripts"))
from build_model import generate
from common import load_mesh, mesh_report, write_json, write_new, sha256
from create_project import create
from detect_tools import detect, select_engine
from export_model import export_3mf
from estimate_print import estimate, parse_gcode

def run(out):
    import numpy as np
    import cadquery as cq
    import trimesh
    import cv2
    from PIL import Image, ImageDraw
    out.mkdir(parents=True,exist_ok=False)
    cases=[]
    def script(name,*args,expected=0):
        r=subprocess.run([sys.executable,str(SKILL/"scripts"/name),*map(str,args)],capture_output=True,text=True,timeout=180,
                         env=__import__("os").environ.copy())
        if r.returncode!=expected:
            raise AssertionError(f"{name}: salida {r.returncode}, esperada {expected}: {r.stderr[-3000:]} {r.stdout[-1000:]}")
        return r
    def check(name,fn):
        start=time.monotonic()
        try:
            details=fn()
            cases.append({"name":name,"status":"passed","seconds":round(time.monotonic()-start,3),"details":details})
        except Exception as exc:
            cases.append({"name":name,"status":"failed","seconds":round(time.monotonic()-start,3),"error":str(exc),"trace":traceback.format_exc()})
        print(cases[-1]["status"],name,flush=True)

    def model(kind,params=None):
        project=create(out,kind,params)
        meta=generate(kind,project,params)
        for item in meta:
            name=item["name"]; stl=project/f"models/{name}.stl"
            m=load_mesh(stl)
            report=mesh_report(m)
            assert not report["critical_failures"],report
            write_json(project/f"validation/{name}-geometry.json",report)
            step=cq.importers.importStep(str(project/f"models/{name}.step"))
            assert abs(step.val().Volume()-item["volume_mm3"])/item["volume_mm3"]<1e-5
            assert abs(abs(m.volume)-item["volume_mm3"])/item["volume_mm3"]<0.02
            export_3mf(m,project/f"models/{name}.3mf")
            loaded=trimesh.load(project/f"models/{name}.3mf",force="mesh")
            assert np.allclose(loaded.extents,m.extents)
            script("render_preview.py",stl,"--output-dir",project/f"renders/{name}","--size",600)
            for path in (project/f"renders/{name}").glob("*.png"):
                with Image.open(path) as img:
                    assert img.size==(600,600)
                    assert np.asarray(img).std()>10
            write_json(project/f"printing/{name}-estimate.json",estimate(m,price=500,power=120,electricity=3))
        script("technical_drawing.py",project/f"models/{meta[0]['name']}.stl","--output-dir",project/"technical-drawings",
               "--project",kind,"--parameters",project/"source/parameters.json","--dxf")
        if kind=="enclosure":
            script("render_preview.py",project/"models/base.stl","--assembly",project/"models/tapa.stl","--explode-mm",80,
                   "--section-z",12,"--views","isometrica","--output-dir",project/"renders/explosion-seccion","--size",900)
        script("analyze_geometry.py",project/f"models/{meta[0]['name']}.stl","--output",project/"validation/analysis.json","--sample-thickness")
        write_new(project/"reports/reporte-final.md",f"# {kind}\n\n{len(meta)} piezas CAD, STL, STEP y 3MF geométrico generadas; BRep reimportado y cotas comparadas.\nSin errores críticos en controles ejecutados. Requiere revisar laminado, autointersecciones, ajuste y resistencia física.\nCostos y tiempos son aproximaciones geométricas.\n")
        return {"project":str(project),"parts":meta,"not_run":["dedicated_self_intersections","real_slicing","physical_fit"]}

    check("01_cubo_20mm",lambda:model("cube"))
    check("02_soporte_L_perforado",lambda:model("bracket"))
    check("03_gabinete_con_tapa",lambda:model("enclosure"))
    check("04_engranaje_evolvente",lambda:model("gear"))
    check("05_organizador_cables",lambda:model("cable"))
    check("06_ensamble_holgura_configurable",lambda:model("assembly",{"clearance":0.4}))

    def photo():
        folder=out/"photo-fixture"; folder.mkdir()
        # Synthetic photographic reference, explicitly not a real-world metrology claim.
        image=Image.new("RGB",(700,400),"white"); draw=ImageDraw.Draw(image)
        draw.rectangle((100,100,500,300),fill="#202020")
        draw.line((100,350,500,350),fill="black",width=3)
        for x in range(100,501,100): draw.line((x,342,x,358),fill="black",width=2)
        draw.text((240,365),"40 mm - synthetic reference",fill="black")
        image.save(folder/"referencia-sintetica.png")
        script("reconstruct_photo.py",folder/"referencia-sintetica.png","--scale-pixels",400,"--scale-mm",40,
               "--thickness",3,"--roi",80,80,450,240,"--output-dir",folder/"reconstruction")
        m=load_mesh(folder/"reconstruction/reconstruccion.stl")
        assert np.allclose(sorted(m.extents),[3,20,40],atol=0.2),m.extents
        assert not mesh_report(m)["critical_failures"]
        script("render_preview.py",folder/"reconstruction/reconstruccion.stl","--output-dir",folder/"renders","--size",600)
        return {"source":"synthetic_scaled_image","measured_extents_mm":m.extents.tolist(),"limits":"No probada con fotografía física ni perspectiva"}
    check("07_reconstruccion_desde_imagen_con_escala",photo)

    def damaged():
        folder=out/"negative-geometry"; folder.mkdir()
        original=trimesh.creation.box(extents=[20,20,20])
        opened=original.copy(); opened.update_faces(np.arange(len(opened.faces))!=0)
        opened.export(folder/"abierta.stl")
        r=mesh_report(load_mesh(folder/"abierta.stl"))
        assert "watertight" in r["critical_failures"]
        script("validate_mesh.py",folder/"abierta.stl","--output",folder/"abierta-report.json",expected=2)
        inverted=original.copy(); inverted.invert(); inverted.export(folder/"invertida.stl")
        r=mesh_report(load_mesh(folder/"invertida.stl")); assert "positive_component_volumes" in r["critical_failures"]
        before=sha256(folder/"invertida.stl")
        script("repair_mesh.py",folder/"invertida.stl","--output",folder/"reparada.stl","--report",folder/"repair-report.json")
        assert sha256(folder/"invertida.stl")==before
        assert not mesh_report(load_mesh(folder/"reparada.stl"))["critical_failures"]
        duplicate=trimesh.Trimesh(vertices=original.vertices,faces=np.vstack([original.faces,original.faces[:1],[0,0,1]]),process=False)
        r=mesh_report(duplicate)
        assert "duplicate_faces" in r["critical_failures"] and "degenerate_faces" in r["critical_failures"]
        two=trimesh.util.concatenate([original,original.copy().apply_translation([40,0,0])])
        assert "components" in mesh_report(two)["critical_failures"]
        return {"detected":["open_boundary","inverted_normals","duplicate_faces","degenerate_faces","disconnected_components"],"original_preserved":True}
    check("08_deteccion_y_reparacion_mallas",damaged)

    def oversize():
        folder=out/"oversize"; folder.mkdir()
        mesh=trimesh.creation.box(extents=[300,20,20]); mesh.export(folder/"300mm.stl")
        script("validate_mesh.py",folder/"300mm.stl","--output",folder/"geometry-report.json",expected=2)
        assert "bed_fit_current_orientation" in mesh_report(mesh)["critical_failures"]
        return {"extents_mm":mesh.extents.tolist(),"bed_fit":"failed as expected"}
    check("09_volumen_P1S_excedido",oversize)

    def controls():
        inv=detect()
        assert select_engine(inv,"mechanical")=="cadquery"
        folder=out/"control-tests"; folder.mkdir()
        script("detect_tools.py","--output",folder/"tools.json")
        a=create(folder,"revision"); b=create(folder,"revision")
        assert a!=b and a.is_dir() and b.is_dir()
        script("create_project.py","../../outside","--root",folder,expected=1)
        stl=out/"cube/rev-001/models/modelo.stl"
        script("export_model.py",stl,"--output",folder/"cube.obj")
        script("export_model.py",stl,"--output",folder/"cube.obj",expected=1)
        script("export_model.py",stl,"--output",folder/"fake.step",expected=1)
        script("export_model.py",stl,"--output",folder/"cube.3mf")
        script("export_model.py",out/"cube/rev-001/models/modelo.step","--output",folder/"cube.stp")
        script("validate_mesh.py",folder/"cube.obj","--output",folder/"obj-report.json")
        script("estimate_print.py",stl,"--output",folder/"estimate.json","--price-kg-mxn",500,"--power-watts",120,"--kwh-mxn",3)
        write_new(folder/"metadata.gcode","; estimated printing time (normal mode) = 1h 20m 3s\n; filament used [g] = 12.3, 2.0\n")
        result=parse_gcode(folder/"metadata.gcode")
        assert result["metrics"]["time_seconds"]==4803
        assert abs(result["metrics"]["filament_g"]-14.3)<1e-6
        for script_path in (SKILL/"scripts").glob("*.py"):
            if script_path.name not in {"common.py","design_templates.py"}: script(script_path.name,"--help")
        return {"checked":["revision_preservation","path_traversal_rejected","overwrite_rejected","mesh_to_fake_step_rejected","3mf_roundtrip","stp_export","obj_import","gcode_metadata_only","CLI_help"]}
    check("10_controles_seguridad_y_CLI",controls)
    report={"generated_utc":datetime.now(timezone.utc).isoformat(),"python":sys.version,"inventory":detect(),"cases":cases,
            "passed":sum(c["status"]=="passed" for c in cases),"failed":sum(c["status"]=="failed" for c in cases),
            "not_run":["native_CAD_in_separate_toolchain_suite","real_slicing_in_separate_toolchain_suite","physical printing","multi-view photogrammetry","dedicated self-intersection test","full manufacturing drawings with feature annotations"]}
    write_json(out/"test-report.json",report)
    lines=["# Reporte de pruebas reales",f"\nAprobadas: {report['passed']}. Fallidas: {report['failed']}.","\n|Prueba|Estado|Segundos|","|---|---|---|"]
    lines += [f"|{c['name']}|{c['status']}|{c['seconds']}|" for c in cases]
    lines += ["\n## Cobertura pendiente"]+[f"- {x}" for x in report["not_run"]]
    lines += ["\nLos STL/STEP se generaron y reimportaron realmente. 3MF contiene geometría sin perfiles. Imágenes sintéticas para probar medición, no precisión de una cámara. Los estimados no provienen de un laminador. Ver test-report.json para evidencia y errores."]
    write_new(out/"test-report.md","\n".join(lines)+"\n")
    return 1 if report["failed"] else 0

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--output",type=Path,required=True)
    sys.exit(run(p.parse_args().output))
