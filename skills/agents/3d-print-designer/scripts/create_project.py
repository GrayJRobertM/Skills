"""Crear proyectos y revisiones nuevas sin sobrescribir; el nombre es un único componente."""
import argparse
from datetime import datetime, timezone
from pathlib import Path
import re
import sys
from common import cli, read_json, write_json, write_new

def create(root,name,parameters=None):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}",name):
        raise ValueError("Nombre inválido; usa letras, números, guiones o guiones bajos")
    base=Path(root).resolve()/name
    base.mkdir(parents=True,exist_ok=True)
    for n in range(1,10000):
        revision=base/f"rev-{n:03d}"
        try: revision.mkdir()
        except FileExistsError: continue
        break
    else: raise ValueError("Demasiadas revisiones")
    for folder in ["source","models","renders","technical-drawings","validation","printing","reports"]:
        (revision/folder).mkdir()
    write_json(revision/"requirements.json",{"project":name,"revision":n,"created_utc":datetime.now(timezone.utc).isoformat(),
               "units":"mm","parameters":parameters or {},"dimensions_verified":[],"dimensions_estimated":[],"dimensions_inferred":[],
               "printer":"Bambu Lab P1S","nozzle_mm":0.4,"material":"PLA","ams":False})
    write_json(revision/"printing/print-settings.json",{"printer":"Bambu Lab P1S","nozzle_mm":0.4,"material":"PLA",
               "nominal_bed_mm":[256,256,256],"xy_margin_mm":5,"layer_height_mm":0.2,"walls":3,"infill":0.2,
               "status":"recommendation_not_a_slicer_profile","orientation":"revisar según cargas y apoyos"})
    write_new(revision/"README.md",f"# {name} — revisión {n}\n\nUnidades: mm. Parámetros en requirements.json. Archivos originales preservados.\nEstado inicial: pendiente de construir y validar; consultar reports al finalizar.\n")
    return revision

@cli
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("name")
    p.add_argument("--root",type=Path,default=Path.cwd())
    p.add_argument("--parameters",help="JSON de parámetros")
    a=p.parse_args()
    print(create(a.root,a.name,read_json(a.parameters) if a.parameters else None))

if __name__=="__main__":
    sys.exit(main())
