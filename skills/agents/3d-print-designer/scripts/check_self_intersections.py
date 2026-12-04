"""Comprobación dedicada PyMeshLab; carga plugin local si autodetección de macOS falla."""
import argparse
import importlib.metadata
from pathlib import Path
import sys
from common import cli, load_mesh, mesh_arguments, write_json

def check(mesh):
    import pymeshlab
    filter_name="compute_selection_by_self_intersections_per_face"
    if filter_name not in pymeshlab.filter_list():
        folder=Path(pymeshlab.__file__).parent
        candidates=list(folder.glob("**/libfilter_select.so"))+list(folder.glob("**/filter_select.dll"))+list(folder.glob("**/libfilter_select.dylib"))
        if len(candidates)!=1: raise RuntimeError("No se encontró plugin de selección PyMeshLab")
        pymeshlab.load_plugin(str(candidates[0]))
    if filter_name not in pymeshlab.filter_list(): raise RuntimeError("Filtro de autointersecciones ausente")
    m=mesh.copy(); m.merge_vertices(digits_vertex=8)
    session=pymeshlab.MeshSet()
    session.add_mesh(pymeshlab.Mesh(vertex_matrix=m.vertices,face_matrix=m.faces))
    session.apply_filter(filter_name)
    faces=int(session.current_mesh().selected_face_number())
    return {"status":"failed" if faces else "passed","intersecting_faces":faces,
            "engine":"pymeshlab","version":importlib.metadata.version("pymeshlab"),
            "limits":"Prueba de intersección de triángulos del filtro; no certifica validez CAD, resistencia ni espesor"}

@cli
def main():
    p=argparse.ArgumentParser(description=__doc__);mesh_arguments(p)
    p.add_argument("--output",required=True)
    a=p.parse_args();r=check(load_mesh(a.input,a.units));write_json(a.output,r)
    print(r)
    return 2 if r["status"]=="failed" else 0

if __name__=="__main__":sys.exit(main())
