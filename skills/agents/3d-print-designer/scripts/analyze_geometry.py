"""Área de voladizos, orientación candidata y espesor local opcional mediante rayos."""
import argparse
import itertools
import sys
from common import cli, mesh_arguments, load_mesh, positive, write_json

@cli
def main():
    import numpy as np
    import trimesh
    p=argparse.ArgumentParser(description=__doc__)
    mesh_arguments(p)
    p.add_argument("--output",required=True)
    p.add_argument("--overhang-angle", type=positive, default=45)
    p.add_argument("--sample-thickness",action="store_true")
    p.add_argument("--samples",type=int,default=256)
    p.add_argument("--minimum-wall",type=positive,default=0.8)
    a=p.parse_args()
    if not 0<a.overhang_angle<90 or not 1<=a.samples<=10000:
        p.error("Ángulo entre 0 y 90; muestras entre 1 y 10000")
    m=load_mesh(a.input,a.units)
    m.merge_vertices()
    normals=m.face_normals
    # Exclude bed contact faces; angle measured from vertical downward.
    overhang=(normals[:,2] < -np.cos(np.radians(a.overhang_angle))) & (m.triangles_center[:,2]>m.bounds[0,2]+0.05)
    e=m.extents
    fits=[list(q) for q in itertools.permutations(range(3)) if all(e[q[i]]<=256 for i in range(3))]
    thickness={"status":"not_run","reason":"Solicitar --sample-thickness (requiere rtree)"}
    if a.sample_thickness:
        try:
            rng=np.random.default_rng(1234)
            ids=rng.choice(len(m.faces),min(a.samples,len(m.faces)),replace=False)
            origins=m.triangles_center[ids]-m.face_normals[ids]*1e-5
            locations, ray_ids,_=m.ray.intersects_location(origins,-m.face_normals[ids],multiple_hits=False)
            distances=np.linalg.norm(locations-origins[ray_ids],axis=1)
            thickness={"status":"passed" if len(distances) and min(distances)>=a.minimum_wall else "failed",
                       "min_sampled_mm":float(min(distances)) if len(distances) else None,
                       "samples_hit":len(distances),"samples_attempted":len(ids),
                       "limit":"Distancia local en dirección normal; no es el mínimo global de paredes"}
        except (ImportError,ModuleNotFoundError) as exc:
            thickness={"status":"not_run","reason":str(exc)}
    write_json(a.output,{"overhang_area_mm2":float(m.area_faces[overhang].sum()),"overhang_angle_deg":a.overhang_angle,
                         "orientation_axis_permutations_fitting_nominal_bed":fits,
                         "orientation_recommendation":"Revisar apoyos y cargas; candidatos geométricos no son óptimos certificados",
                         "sampled_wall_thickness":thickness,
                         "bridges":{"status":"not_run","reason":"Requiere laminado/capas"},
                         "strength":{"status":"not_run","reason":"Requiere cargas, material, orientación y pruebas"}})

if __name__=="__main__":
    sys.exit(main())
