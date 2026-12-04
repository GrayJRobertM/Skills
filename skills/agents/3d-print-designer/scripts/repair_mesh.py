"""Reparación conservadora a una copia: vértices, caras duplicadas/degeneradas y orientación."""
import argparse
import sys
from common import cli, mesh_arguments, load_mesh, mesh_report, output_available, write_json, sha256

@cli
def main():
    import trimesh
    p=argparse.ArgumentParser(description=__doc__)
    mesh_arguments(p)
    p.add_argument("--output", required=True)
    p.add_argument("--report", required=True)
    a=p.parse_args()
    dest=output_available(a.output)
    if dest.suffix.lower() != ".stl":
        p.error("La copia reparada debe ser STL en milímetros")
    output_available(a.report)
    original_hash=sha256(a.input)
    m=load_mesh(a.input,a.units)
    before=mesh_report(m)
    m.merge_vertices(digits_vertex=8)
    m.update_faces(m.nondegenerate_faces())
    m.update_faces(m.unique_faces())
    m.remove_unreferenced_vertices()
    trimesh.repair.fix_normals(m, multibody=True)
    # Never fill holes automatically: an opening can be intentional.
    m.export(dest, file_type="stl")
    after=mesh_report(load_mesh(dest))
    write_json(a.report,{"before":before,"after":after,"original_sha256":original_hash,
                         "original_unchanged":original_hash==sha256(a.input),
                         "operations":["merge_vertices_1e-8mm","remove_degenerate_duplicate_faces","fix_normals"],
                         "limits":"Sin rellenar huecos, remallar o reparar autointersecciones"})
    return 2 if after["critical_failures"] else 0

if __name__ == "__main__":
    sys.exit(main())
