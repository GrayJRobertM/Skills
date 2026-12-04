"""Recrear en CadQuery; editar parámetros y exportar a otra revisión."""
import json
from pathlib import Path
import cadquery as cq
p=json.loads(Path(__file__).with_name("parameters.json").read_text())
result=cq.Workplane("XY").polyline(p["outer_mm"]).close().extrude(p["thickness_mm"])
for hole in p["holes_mm"]:
    result=result.cut(cq.Workplane("XY").polyline(hole).close().extrude(p["thickness_mm"]))
