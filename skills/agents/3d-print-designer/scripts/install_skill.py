"""Instalar una copia global sin sobrescribir ni modificar otras skills."""
import argparse
import hashlib
from pathlib import Path
import shutil
import sys
from common import cli, write_json
from package_skill import distributable

@cli
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument("--root",type=Path,default=Path.home()/".agents/skills")
    p.add_argument("--report",type=Path,required=True)
    a=p.parse_args()
    if not (a.source/"SKILL.md").is_file(): raise ValueError("Falta SKILL.md")
    if a.report.exists(): raise FileExistsError(a.report)
    dest=a.root/"3d-print-designer"
    dest.mkdir(parents=True,exist_ok=False)
    manifest={}
    for path,rel in distributable(a.source):
        target=dest/rel;target.parent.mkdir(parents=True,exist_ok=True)
        with target.open("xb") as f: f.write(path.read_bytes())
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        assert digest==hashlib.sha256(target.read_bytes()).hexdigest()
        manifest[rel.as_posix()]=digest
    write_json(dest/"MANIFEST.json",manifest)
    write_json(a.report,{"installed":True,"path":str(dest.resolve()),"files_verified":len(manifest),
                         "other_skills_modified":False,"discovery_verified":False,
                         "next":"Comprobar skills/list con forceReload o selector de Codex"})
    print(dest.resolve())

if __name__=="__main__":
    sys.exit(main())
