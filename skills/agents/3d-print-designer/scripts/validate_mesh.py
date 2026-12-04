"""Validar sin alterar el original; salida 2 si hay errores críticos, 1 si no pudo analizar."""
import argparse
import sys
from common import cli, mesh_arguments, load_mesh, mesh_report, positive, sha256, write_json

@cli
def main():
    p = argparse.ArgumentParser(description=__doc__)
    mesh_arguments(p)
    p.add_argument("--output", required=True)
    p.add_argument("--bed", nargs=3, type=positive, default=[256,256,256])
    p.add_argument("--margin", type=float, default=0)
    p.add_argument("--expected-components", type=int, default=1)
    p.add_argument("--min-feature", type=positive, default=0.8)
    p.add_argument("--self-intersections", action="store_true", help="Ejecutar filtro dedicado PyMeshLab instalado")
    a = p.parse_args()
    if a.margin < 0 or a.expected_components < 1 or 2*a.margin >= min(a.bed[:2]):
        p.error("Margen o número de componentes inválido")
    r = mesh_report(load_mesh(a.input,a.units), a.bed, a.margin,a.expected_components,a.min_feature)
    if a.self_intersections:
        from check_self_intersections import check
        result=check(load_mesh(a.input,a.units))
        r["checks"]["self_intersections"]={**result,"critical":True}
        if result["status"]=="failed":
            r["critical_failures"].append("self_intersections")
            r["status"]="failed"
    r.update({"source": str(a.input.resolve()), "sha256": sha256(a.input), "source_units": a.units})
    write_json(a.output,r)
    print(r["status"], r["critical_failures"])
    return 2 if r["critical_failures"] else 0

if __name__ == "__main__":
    sys.exit(main())
