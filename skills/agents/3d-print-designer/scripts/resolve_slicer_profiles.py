"""Expandir inherits/include de perfiles oficiales locales sin modificar la aplicación."""
import argparse
from pathlib import Path
import sys
from common import cli, read_json, write_json, sha256

def resolve(root,category,name,stack=None,evidence=None):
    stack=stack or []
    evidence=evidence if evidence is not None else {}
    if name in stack: raise ValueError("Ciclo de perfiles: "+" -> ".join(stack+[name]))
    if len(stack)>30: raise ValueError("Herencia excesivamente profunda")
    folder=(Path(root)/category).resolve()
    files={p.stem:p for p in folder.glob("*.json") if p.resolve().parent==folder}
    if name not in files: raise ValueError(f"Perfil local no encontrado: {category}/{name}")
    path=files[name]
    data=read_json(path)
    evidence[str(path)] = sha256(path)
    result={}
    parents=data.get("inherits",[])
    if isinstance(parents,str): parents=[parents] if parents else []
    for parent in parents:
        result.update(resolve(root,category,parent,stack+[name],evidence))
    includes=data.get("include",[])
    if isinstance(includes,str): includes=[includes]
    for included in includes:
        result.update(resolve(root,category,included,stack+[name],evidence))
    result.update({k:v for k,v in data.items() if k not in {"inherits","include"}})
    return result

@cli
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--vendor-root",type=Path,required=True,help="Directorio BBL de recursos oficiales instalados")
    p.add_argument("--machine",default="Bambu Lab P1S 0.4 nozzle")
    p.add_argument("--process",default="0.20mm Standard @BBL X1C")
    p.add_argument("--filament",default="Generic PLA")
    p.add_argument("--bed-type",default="Textured PEI Plate")
    p.add_argument("--output-dir",type=Path,required=True)
    a=p.parse_args()
    evidence={}; profiles={}
    for category,name in [("machine",a.machine),("process",a.process),("filament",a.filament)]:
        profiles[category]=resolve(a.vendor_root,category,name,evidence=evidence)
    for category in ["process","filament"]:
        allowed=profiles[category].get("compatible_printers",[])
        if allowed and a.machine not in allowed: raise ValueError(f"{category} no declara compatibilidad con {a.machine}")
    profiles["process"]["curr_bed_type"]=a.bed_type
    a.output_dir.mkdir(parents=True,exist_ok=False)
    for category,data in profiles.items(): write_json(a.output_dir/f"{category}.json",data)
    write_json(a.output_dir/"provenance.json",{"sources_sha256":evidence,"machine":a.machine,"process":a.process,
               "filament":a.filament,"bed_type":a.bed_type,"policy":"Heredados expandidos desde recursos locales; revisar antes de laminar"})
    print(a.output_dir.resolve())

if __name__=="__main__": sys.exit(main())
