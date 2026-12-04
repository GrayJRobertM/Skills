"""PNG de la geometría real usando Matplotlib Agg; sin GUI ni imágenes artificiales."""
import argparse
from pathlib import Path
import sys
from common import cli, mesh_arguments, load_mesh, output_available

VIEWS={"isometrica":(28,-55),"frontal":(0,-90),"posterior":(0,90),"lateral":(0,0),"superior":(90,-90),"inferior":(-90,-90)}

def render(mesh,output,view="isometrica",size=1200):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    import numpy as np
    dest=output_available(output)
    if len(mesh.faces)>200000: raise ValueError("Render limitado a 200000 caras; exportar copia menos densa")
    fig=plt.figure(figsize=(size/150,size/150),dpi=150,facecolor="#f3f4f6")
    ax=fig.add_subplot(111,projection="3d",computed_zorder=True)
    ax.set_facecolor("#f3f4f6")
    light=np.array([0.3,-0.5,0.8]); light/=np.linalg.norm(light)
    shade=0.48+0.45*np.maximum(0,mesh.face_normals@light)
    colors=np.column_stack((shade*0.25,shade*0.62,shade*0.85,np.ones(len(shade))))
    ax.add_collection3d(Poly3DCollection(mesh.triangles,facecolors=colors,linewidths=0.03,edgecolors="#31516a" if len(mesh.faces)<3000 else "none"))
    center=mesh.bounds.mean(axis=0); radius=max(mesh.extents)*0.6
    ax.set_xlim(center[0]-radius,center[0]+radius)
    ax.set_ylim(center[1]-radius,center[1]+radius)
    ax.set_zlim(center[2]-radius,center[2]+radius)
    ax.set_box_aspect((1,1,1)); ax.set_proj_type("ortho"); ax.view_init(*VIEWS[view])
    ax.set_xlabel("X (mm)"); ax.set_ylabel("Y (mm)"); ax.set_zlabel("Z (mm)")
    ax.set_title(f"{view.capitalize()} · {mesh.extents[0]:.2f} × {mesh.extents[1]:.2f} × {mesh.extents[2]:.2f} mm")
    fig.savefig(dest,dpi=150)
    plt.close(fig)

@cli
def main():
    p=argparse.ArgumentParser(description=__doc__)
    mesh_arguments(p)
    p.add_argument("--output-dir",type=Path,required=True)
    p.add_argument("--views",nargs="+",choices=list(VIEWS),default=["isometrica","frontal","lateral","superior"])
    p.add_argument("--size",type=int,default=1200)
    p.add_argument("--assembly",type=Path,nargs="*",default=[],help="Otras piezas ya colocadas en coordenadas de ensamble")
    p.add_argument("--explode-mm",type=float,default=0,help="Separación visual en X de piezas; no cambia modelos originales")
    p.add_argument("--section-z",type=float,help="Sección real al nivel Z indicado, en mm")
    a=p.parse_args()
    if not 300<=a.size<=4096: p.error("Resolución entre 300 y 4096 px")
    m=load_mesh(a.input,a.units)
    if a.assembly:
        import trimesh
        pieces=[m]
        for i,path in enumerate(a.assembly,1):
            part=load_mesh(path,a.units)
            part.apply_translation([i*a.explode_mm,0,0])
            pieces.append(part)
        m=trimesh.util.concatenate(pieces)
    for v in a.views: render(m,a.output_dir/f"{v}.png",v,a.size)
    if a.section_z is not None:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        section=m.section(plane_origin=[0,0,a.section_z],plane_normal=[0,0,1])
        if section is None: raise ValueError("La sección no intersecta la malla")
        dest=output_available(a.output_dir/"seccion.png")
        fig,ax=plt.subplots(figsize=(a.size/150,a.size/150),dpi=150)
        for path in section.discrete: ax.plot(path[:,0],path[:,1],color="#245e7e")
        ax.set_aspect("equal"); ax.set_xlabel("X (mm)"); ax.set_ylabel("Y (mm)")
        ax.set_title(f"Sección real Z={a.section_z:g} mm")
        fig.savefig(dest); plt.close(fig)

if __name__=="__main__":
    sys.exit(main())
