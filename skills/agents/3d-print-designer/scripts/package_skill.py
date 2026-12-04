"""Empaquetar fuentes y ejemplos vigentes; no incluye entornos ni ejecuciones anteriores."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import zipfile
from common import cli, output_available

def distributable(root):
    kept=set()
    for filename in ["test-report.json","toolchain-report.json"]:
        successful=[]
        for report in Path(root).glob("examples/*/"+filename):
            data=json.loads(report.read_text(encoding="utf-8"))
            if data.get("failed")==0:
                successful.append((data.get("generated_utc",""),report.parent.name))
        if successful: kept.add(max(successful)[1])
    for path in sorted(Path(root).rglob("*")):
        rel=path.relative_to(root)
        if path.is_symlink(): raise ValueError(f"No se empaquetan enlaces simbólicos: {rel}")
        if not path.is_file(): continue
        if rel.as_posix()=="MANIFEST.json": continue
        if any(x in {"__pycache__",".venv",".DS_Store"} or x.endswith(".pyc") for x in rel.parts): continue
        if rel.parts[0]=="examples" and rel.parts[1] not in kept: continue
        yield path,rel

@cli
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    out=output_available(a.output)
    if out.resolve().is_relative_to(a.source.resolve()): raise ValueError("Guardar ZIP fuera de la carpeta de la skill")
    manifest={}
    with zipfile.ZipFile(out,"x",zipfile.ZIP_DEFLATED) as z:
        for path,rel in distributable(a.source):
            data=path.read_bytes()
            manifest[rel.as_posix()]=hashlib.sha256(data).hexdigest()
            z.writestr("3d-print-designer/"+rel.as_posix(),data)
        z.writestr("3d-print-designer/MANIFEST.json",json.dumps(manifest,indent=2))
    print(json.dumps({"zip":str(out.resolve()),"files":len(manifest),"bytes":out.stat().st_size,
                      "sha256":hashlib.sha256(out.read_bytes()).hexdigest()}))

if __name__=="__main__":
    sys.exit(main())
