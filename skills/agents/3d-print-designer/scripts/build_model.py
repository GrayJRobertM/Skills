"""Construir plantillas paramétricas CadQuery y exportar STL/STEP/Python editables."""
import argparse
from pathlib import Path
import shutil
import sys
from common import cli, read_json, write_json, write_new
from design_templates import build, DEFAULTS

def generate(kind,folder,params=None):
    import cadquery as cq
    folder=Path(folder)
    if any((folder/d).exists() and any((folder/d).iterdir()) for d in ["source","models"]):
        raise FileExistsError("Revisión con modelos/fuentes existentes; crea otra revisión")
    parts,p=build(kind,params)
    for d in ["source","models"]: (folder/d).mkdir(parents=True,exist_ok=True)
    write_json(folder/"source/parameters.json",p)
    # Self-contained source engine, alongside a short editable entrypoint.
    shutil.copyfile(Path(__file__).with_name("design_templates.py"),folder/"source/design_templates.py")
    write_new(folder/"source/model.py",f'''"""Diseño editable en mm. Editar parameters.json y exportar a otra revisión."""
import json
from pathlib import Path
from design_templates import build
parameters=json.loads(Path(__file__).with_name("parameters.json").read_text())
parts,parameters=build({kind!r},parameters)
result=next(iter(parts.values()))
''')
    metadata=[]
    for name,obj in parts.items():
        cq.exporters.export(obj,str(folder/f"models/{name}.step"),exportType="STEP")
        cq.exporters.export(obj,str(folder/f"models/{name}.stl"),exportType="STL",tolerance=0.02,angularTolerance=0.1)
        bounds=obj.val().BoundingBox()
        metadata.append({"name":name,"brep_valid":obj.val().isValid(),"volume_mm3":obj.val().Volume(),
                         "extents_mm":[bounds.xlen,bounds.ylen,bounds.zlen]})
    write_json(folder/"source/build-report.json",{"engine":"cadquery","kind":kind,"parameters":p,"parts":metadata,
                        "notes":"Piezas exportadas individualmente en origen; no es una cama ni AMS configurado"})
    return metadata

@cli
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("kind",choices=list(DEFAULTS))
    p.add_argument("--project",type=Path,required=True)
    p.add_argument("--parameters")
    a=p.parse_args()
    print(generate(a.kind,a.project,read_json(a.parameters) if a.parameters else None))

if __name__=="__main__":
    sys.exit(main())
