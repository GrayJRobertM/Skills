"""Plano general PDF/SVG real, vistas ortogonales, cotas envolventes y tabla de parámetros."""
import argparse
from datetime import datetime
from pathlib import Path
import sys
from common import cli, mesh_arguments, load_mesh, output_available, read_json

def projected_edges(mesh,axes):
    """Aristas marcadas y siluetas; suprimir diagonales coplanares de triangulación."""
    import numpy as np
    m=mesh.copy(); m.merge_vertices()
    adjacent=m.face_adjacency
    normals=m.face_normals[adjacent]
    angle=np.arccos(np.clip((normals[:,0]*normals[:,1]).sum(axis=1),-1,1))
    view_axis=next(i for i in range(3) if i not in axes)
    a,b=normals[:,0,view_axis],normals[:,1,view_axis]
    silhouette=(a*b < -1e-10) | (((np.abs(a)<1e-8) ^ (np.abs(b)<1e-8)) & (angle>1e-5))
    keep=(angle>np.radians(30)) | silhouette
    edges=m.face_adjacency_edges[keep]
    all_edges,counts=np.unique(np.sort(m.edges,axis=1),axis=0,return_counts=True)
    if np.any(counts==1): edges=np.vstack([edges,all_edges[counts==1]])
    points=m.vertices[edges][:,:,axes]
    return points[np.linalg.norm(points[:,0]-points[:,1],axis=1)>1e-8]

@cli
def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import LineCollection
    p=argparse.ArgumentParser(description=__doc__)
    mesh_arguments(p)
    p.add_argument("--output-dir",type=Path,required=True)
    p.add_argument("--project",default="Pieza")
    p.add_argument("--revision",default="001")
    p.add_argument("--material",default="PLA (confirmar uso)")
    p.add_argument("--parameters",help="JSON de cotas nominales, diámetros, radios, holguras y espesores")
    p.add_argument("--bom",help="JSON de lista de componentes para ensambles")
    p.add_argument("--dxf",action="store_true",help="DXF de aristas proyectadas y cotas envolventes; requiere ezdxf")
    a=p.parse_args()
    m=load_mesh(a.input,a.units)
    if len(m.faces)>100000: raise ValueError("Plano limitado a 100000 caras")
    pdf=output_available(a.output_dir/"plano-general.pdf")
    svg=output_available(a.output_dir/"plano-general.svg")
    fig=plt.figure(figsize=(11.69,8.27))
    for index,(title,axes) in enumerate([("Frontal (XZ)",(0,2)),("Lateral (YZ)",(1,2)),("Superior (XY)",(0,1))],1):
        ax=fig.add_subplot(2,2,index)
        ax.add_collection(LineCollection(projected_edges(m,axes),colors="#192c3a",linewidths=0.55))
        mins=m.bounds[0,list(axes)]; maxs=m.bounds[1,list(axes)]
        span=max(maxs-mins); pad=span*0.18
        ax.set_xlim(mins[0]-pad,maxs[0]+pad); ax.set_ylim(mins[1]-pad,maxs[1]+pad)
        ax.set_aspect("equal"); ax.set_title(title); ax.axis("off")
        y=mins[1]-pad*0.5
        ax.annotate("",(mins[0],y),(maxs[0],y),arrowprops={"arrowstyle":"<->","lw":0.7})
        ax.text((mins[0]+maxs[0])/2,y,f"{maxs[0]-mins[0]:.2f} mm",ha="center",va="top",fontsize=9)
        x=maxs[0]+pad*0.4
        ax.annotate("",(x,mins[1]),(x,maxs[1]),arrowprops={"arrowstyle":"<->","lw":0.7})
        ax.text(x,(mins[1]+maxs[1])/2,f"{maxs[1]-mins[1]:.2f} mm",rotation=90,va="center",fontsize=9)
    text=[f"Proyecto: {a.project}",f"Revisión: {a.revision}",f"Fecha: {datetime.now().astimezone().isoformat(timespec='minutes')}",
          f"Material: {a.material}","Unidades: mm · Escala gráfica ajustada / no medir papel",
          "Proyección de aristas/siluetas; puede incluir líneas ocultas.","Cotas envolventes; verificar detalles contra CAD nominal."]
    if a.parameters:
        text += ["Parámetros nominales (ver ubicación en fuente CAD):"]+[f"{k}: {v}" for k,v in read_json(a.parameters).items()]
    if a.bom: text += ["Componentes: "+str(read_json(a.bom))]
    ax=fig.add_subplot(224); ax.axis("off"); ax.text(0,1,"\n".join(text),va="top",fontsize=8,wrap=True)
    fig.suptitle(f"{a.project} — plano general · Rev. {a.revision}")
    fig.tight_layout(); fig.savefig(pdf); fig.savefig(svg); plt.close(fig)
    if a.dxf:
        import ezdxf
        import numpy as np
        for label,axes in [("frontal",(0,2)),("lateral",(1,2)),("superior",(0,1))]:
            dest=output_available(a.output_dir/f"{label}.dxf")
            doc=ezdxf.new("R2010"); doc.units=4
            space=doc.modelspace(); seen=set()
            for start,end in projected_edges(m,axes):
                key=tuple(sorted((tuple(np.round(start,6)),tuple(np.round(end,6)))))
                if key not in seen:
                    space.add_line(start,end); seen.add(key)
            low=m.bounds[0,list(axes)]; high=m.bounds[1,list(axes)]
            pad=max(high-low)*0.1
            space.add_linear_dim(base=(low[0],low[1]-pad),p1=(low[0],low[1]),p2=(high[0],low[1]),angle=0).render()
            space.add_text("PROYECCION DE MALLA - NO PERFIL DE CORTE",height=max(pad/3,0.5)).set_placement((low[0],high[1]+pad))
            doc.saveas(dest)
    print(pdf.resolve())

if __name__=="__main__":
    sys.exit(main())
