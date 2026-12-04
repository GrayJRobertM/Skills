"""Utilidades locales compartidas. Los archivos de entrada nunca se ejecutan."""
import argparse
import functools
import hashlib
import json
import math
import sys
from pathlib import Path

MAX_BYTES = 100 * 1024 * 1024


def cli(fn):
    @functools.wraps(fn)
    def wrapped():
        try:
            return fn()
        except (Exception,) as exc:
            print(f"Error: {type(exc).__name__}: {exc}", file=sys.stderr)
            return 1
    return wrapped


def positive(value):
    n = float(value)
    if not math.isfinite(n) or n <= 0:
        raise argparse.ArgumentTypeError("Debe ser un número positivo finito")
    return n


def read_json(path):
    p = Path(path)
    if p.stat().st_size > MAX_BYTES:
        raise ValueError("JSON demasiado grande")
    return json.loads(p.read_text(encoding="utf-8"))


def write_json(path, data):
    write_new(path, json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def write_new(path, data):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("xb" if isinstance(data, bytes) else "x", **({} if isinstance(data, bytes) else {"encoding": "utf-8"})) as f:
        f.write(data)


def output_available(path):
    p = Path(path)
    if p.exists():
        raise FileExistsError(f"No se sobrescribe {p}; usa otra revisión")
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def sha256(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1048576), b""):
            h.update(chunk)
    return h.hexdigest()


def load_mesh(path, units="mm"):
    import numpy as np
    import trimesh
    p = Path(path)
    if p.stat().st_size > MAX_BYTES:
        raise ValueError("Archivo mayor a 100 MiB; dividir o revisar manualmente")
    # Deliberately exclude archive/scene formats and external OBJ material loading.
    if p.suffix.lower() not in {".stl", ".obj", ".ply"}:
        raise ValueError("Validación: usa STL, OBJ o PLY; exporta escenas/CAD primero a STL")
    if p.suffix.lower() == ".obj":
        with p.open("rb") as f:
            raw = trimesh.exchange.obj.load_obj(f, resolver=None, skip_materials=True)
        if "geometry" in raw and len(raw["geometry"]) == 1:
            raw = next(iter(raw["geometry"].values()))
        if "vertices" not in raw or "faces" not in raw:
            raise ValueError("OBJ con múltiples objetos: exporta cada pieza a STL")
        mesh = trimesh.Trimesh(**{k: raw[k] for k in ("vertices", "faces")}, process=False)
    else:
        mesh = trimesh.load(p, process=False, force="mesh")
    if not isinstance(mesh, trimesh.Trimesh) or len(mesh.faces) == 0:
        raise ValueError("Malla vacía o formato no admitido")
    if len(mesh.faces) > 1_000_000:
        raise ValueError("Más de un millón de caras: simplifica una copia primero")
    if not np.isfinite(mesh.vertices).all():
        raise ValueError("Coordenadas NaN o infinitas")
    mesh.apply_scale({"mm": 1, "cm": 10, "m": 1000, "in": 25.4}[units])
    return mesh


def mesh_arguments(parser):
    parser.add_argument("input", type=Path)
    parser.add_argument("--units", choices=["mm", "cm", "m", "in"], default="mm")


def mesh_report(mesh, bed=(256, 256, 256), margin=0, expected_components=1, min_feature=0.8):
    import numpy as np
    raw_count = len(mesh.vertices)
    m = mesh.copy()
    m.merge_vertices(digits_vertex=8)
    edges, counts = np.unique(np.sort(m.edges, axis=1), axis=0, return_counts=True)
    faces_sorted = np.sort(m.faces, axis=1)
    duplicates = len(m.faces) - len(np.unique(faces_sorted, axis=0))
    degenerate = int(np.count_nonzero(m.area_faces <= 1e-12))
    comps = list(m.split(only_watertight=False, repair=False))
    volumes = [float(c.volume) for c in comps]
    extents = m.extents.tolist()
    checks = {}

    def check(name, passed, details, critical=True):
        checks[name] = {"status": "passed" if passed else "failed", "critical": critical, "details": details}

    check("finite_coordinates", True, "Coordenadas finitas")
    check("watertight", bool(m.is_watertight), {"boundary_edges": int(sum(counts == 1))})
    check("edge_manifold", bool(np.all(counts == 2)), {"nonmanifold_edges": int(sum(counts > 2))})
    # Vertex link must be one cycle for a closed 2-manifold (detect bow-tie vertices).
    links = [dict() for _ in m.vertices]
    for face in m.faces:
        for i in range(3):
            v, a, b = map(int, (face[i], face[(i+1)%3], face[(i+2)%3]))
            links[v].setdefault(a, set()).add(b)
            links[v].setdefault(b, set()).add(a)
    bad_links = 0
    for link in links:
        if not link:
            continue
        seen, stack = set(), [next(iter(link))]
        while stack:
            v = stack.pop()
            if v not in seen:
                seen.add(v)
                stack.extend(link[v] - seen)
        bad_links += int(len(seen) != len(link) or any(len(n) != 2 for n in link.values()))
    check("vertex_manifold", bad_links == 0, {"invalid_vertex_links": bad_links})
    check("winding_consistent", bool(m.is_winding_consistent), "Consistencia topológica de orientación")
    check("positive_component_volumes", all(v > 1e-9 for v in volumes), {"signed_mm3": volumes})
    check("degenerate_faces", degenerate == 0, {"count": degenerate})
    check("duplicate_faces", duplicates == 0, {"count": duplicates})
    check("duplicate_vertices", True, {"merged_for_analysis_only": raw_count-len(m.vertices), "note": "STL repite vértices por diseño; no es por sí solo un defecto"}, False)
    check("components", len(comps) == expected_components, {"actual": len(comps), "expected": expected_components})
    # Fit in the supplied orientation, XY margins on both sides; does not check placement.
    usable = [bed[0]-2*margin, bed[1]-2*margin, bed[2]]
    check("bed_fit_current_orientation", all(a <= b+1e-6 for a,b in zip(extents, usable)), {"extents_mm": extents, "usable_mm": usable})
    check("plausible_scale", min(extents) >= 0.1 and max(extents) <= 10000, "Heurística: confirmar unidades y medida conocida", False)
    checks["self_intersections"] = {"status": "not_run", "critical": True, "details": "Se requiere un comprobador dedicado; manifold no descarta intersecciones"}
    checks["wall_thickness"] = {"status": "not_run", "critical": True, "details": "Usa analyze_geometry --sample-thickness; muestreo no demuestra espesor mínimo global", "target_mm": min_feature}
    failed = [k for k,v in checks.items() if v["status"] == "failed" and v["critical"]]
    return {"schema_version": 1, "units": "mm", "checks": checks, "critical_failures": failed,
            "status": "failed" if failed else "requires_review", "ready_to_print": False,
            "vertices": len(m.vertices), "faces": len(m.faces), "bounds_mm": m.bounds.tolist(),
            "extents_mm": extents, "volume_mm3": float(m.volume), "surface_area_mm2": float(m.area),
            "limits": "Requiere revisar autointersecciones, espesores, orientación, tolerancias y laminado. No certifica resistencia."}
