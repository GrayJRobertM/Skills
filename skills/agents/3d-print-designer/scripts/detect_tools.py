"""Inventario real de ejecutables, versiones y módulos; no instala ni lanza GUIs."""
import argparse
import importlib.util
import importlib.metadata
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from common import cli, read_json, write_json

NAMES={"openscad":["openscad"],"blender":["blender"],"freecad":["FreeCADCmd","freecadcmd","FreeCAD","freecad"],
       "bambu":["bambu-studio","BambuStudio"],"orca":["orca-slicer","OrcaSlicer"]}
APPS={"openscad":"OpenSCAD.app/Contents/MacOS/OpenSCAD","blender":"Blender.app/Contents/MacOS/Blender",
      "freecad":"FreeCAD.app/Contents/MacOS/FreeCADCmd","bambu":"BambuStudio.app/Contents/MacOS/BambuStudio",
      "orca":"OrcaSlicer.app/Contents/MacOS/OrcaSlicer"}
PACKAGES={"numpy":"numpy","trimesh":"trimesh","matplotlib":"matplotlib","PIL":"Pillow",
          "cv2":"opencv-python-headless","cadquery":"cadquery","rtree":"rtree","pymeshlab":"pymeshlab"}

def probe(executable, flag, timeout=15):
    try:
        result=subprocess.run([str(executable),flag],capture_output=True,text=True,timeout=timeout,check=False)
        return {"exit_code":result.returncode,"text":(result.stdout+result.stderr)[:16000]}
    except (OSError,subprocess.TimeoutExpired) as exc:
        return {"error":str(exc)}

def detect(overrides=None):
    overrides=overrides or {}
    result={"os":platform.system(),"python":sys.version,"python_executable":sys.executable,"tools":{},"modules":{}}
    for key,names in NAMES.items():
        candidates=[Path(overrides[key])] if key in overrides else []
        candidates += [Path(x) for n in names if (x:=shutil.which(n))]
        if platform.system()=="Darwin":
            candidates += [Path("/Applications")/APPS[key],Path.home()/"Applications"/APPS[key]]
            if key=="freecad":
                candidates += [Path("/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd"),Path.home()/"Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd"]
        if platform.system()=="Windows":
            for root in [os.getenv("ProgramFiles"),os.getenv("LOCALAPPDATA")]:
                if root:
                    for folder in {"bambu":["Bambu Studio"],"orca":["OrcaSlicer"],"openscad":["OpenSCAD"],"blender":["Blender Foundation/Blender"],"freecad":["FreeCAD 1.0","FreeCAD 1.1"]}[key]:
                        candidates.extend(Path(root).joinpath(folder).glob("*.exe"))
        found=next((p.resolve() for p in candidates if p.is_file() and os.access(p,os.X_OK)),None)
        result["tools"][key]={"available":bool(found),"path":str(found) if found else None}
        if found:
            result["tools"][key]["version_probe"]=probe(found,"--version")
            if key in {"bambu","orca","openscad"}:
                result["tools"][key]["help_probe"]=probe(found,"--help")
            probes=[v for k,v in result["tools"][key].items() if k.endswith("_probe")]
            result["tools"][key]["operational"]=any(v.get("exit_code")==0 for v in probes)
    for module,dist in PACKAGES.items():
        found=importlib.util.find_spec(module) is not None
        version=None
        if found:
            try: version=importlib.metadata.version(dist)
            except importlib.metadata.PackageNotFoundError: pass
        result["modules"][module]={"available":found,"version":version}
    return result

def select_engine(inventory,kind):
    order={"parametric":["openscad","cadquery","freecad"],"mechanical":["cadquery","freecad","openscad"],
           "organic":["blender"],"drawing":["freecad","cadquery"],"mesh":["trimesh"]}[kind]
    for name in order:
        item=(inventory["tools"] if name in NAMES else inventory["modules"]).get(name,{})
        if item.get("available") and item.get("operational",True): return name
    return None

@cli
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output")
    p.add_argument("--paths",help="JSON opcional con rutas explícitas de ejecutables de confianza")
    p.add_argument("--kind",choices=["parametric","mechanical","organic","drawing","mesh"],default="mechanical")
    a=p.parse_args()
    inv=detect(read_json(a.paths) if a.paths else None)
    inv["selected_engine"]=select_engine(inv,a.kind)
    inv["installation_policy"]="No instalar automáticamente. Pedir autorización; ver references/cad-engines.md"
    if a.output: write_json(a.output,inv)
    else: print(json.dumps(inv,indent=2,ensure_ascii=False))

if __name__=="__main__":
    sys.exit(main())
