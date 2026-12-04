"""Exportar mallas, BRep STEP/STP o fuente OpenSCAD. Nunca convertir malla en STEP falso."""
import argparse
from pathlib import Path
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET
from common import cli, load_mesh, output_available, positive
from detect_tools import detect

def export_3mf(mesh,output):
    """3MF Core, un objeto geométrico en milímetros sin perfiles/colores de laminador."""
    dest=output_available(output)
    ns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
    ET.register_namespace("",ns)
    def sub(parent,tag,**attrs): return ET.SubElement(parent,"{"+ns+"}"+tag,attrs)
    model=ET.Element("{"+ns+"}model",{"unit":"millimeter","{http://www.w3.org/XML/1998/namespace}lang":"es"})
    meta=sub(model,"metadata",name="Title"); meta.text="Geometría; sin perfil de impresión"
    resources=sub(model,"resources"); obj=sub(resources,"object",id="1",type="model")
    m=sub(obj,"mesh"); verts=sub(m,"vertices"); triangles=sub(m,"triangles")
    for x,y,z in mesh.vertices: sub(verts,"vertex",x=str(float(x)),y=str(float(y)),z=str(float(z)))
    for a,b,c in mesh.faces: sub(triangles,"triangle",v1=str(int(a)),v2=str(int(b)),v3=str(int(c)))
    sub(sub(model,"build"),"item",objectid="1")
    with zipfile.ZipFile(dest,"x",zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml",'<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr("_rels/.rels",'<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr("3D/3dmodel.model",ET.tostring(model,encoding="utf-8",xml_declaration=True))

@cli
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--units",choices=["mm","cm","m","in"],default="mm")
    p.add_argument("--scale",type=positive,default=1)
    p.add_argument("--trusted-source",action="store_true",help="Autoriza ejecutar SCAD local revisado, incluidos sus imports")
    a=p.parse_args()
    dest=output_available(a.output)
    src=a.input.suffix.lower(); dst=dest.suffix.lower()
    if src==".scad":
        if not a.trusted_source: raise ValueError("Revisar SCAD e imports antes de --trusted-source")
        if dst not in {".stl",".3mf",".off"}: raise ValueError("Exportación OpenSCAD admitida: STL, 3MF, OFF")
        if a.scale!=1 or a.units!="mm": raise ValueError("Ajustar unidades/escala en fuente SCAD")
        tool=detect()["tools"]["openscad"]
        if not tool["available"]: raise RuntimeError("OpenSCAD no instalado")
        subprocess.run([tool["path"],"-o",str(dest),str(a.input.resolve())],check=True,timeout=180)
    elif src in {".step",".stp"}:
        import cadquery as cq
        if a.units!="mm": raise ValueError("STEP conserva unidades internas; no forzar --units")
        shape=cq.importers.importStep(str(a.input))
        if a.scale!=1: shape=cq.Workplane(obj=shape.val().scale(a.scale))
        if dst not in {".step",".stp",".stl",".3mf"}: raise ValueError("STEP a STEP/STP/STL/3MF")
        cq.exporters.export(shape,str(dest),exportType={".step":"STEP",".stp":"STEP",".stl":"STL",".3mf":"3MF"}[dst])
    else:
        if dst not in {".stl",".obj",".ply",".3mf"}: raise ValueError("Malla a STL/OBJ/PLY/3MF; STEP requiere BRep CAD original")
        mesh=load_mesh(a.input,a.units); mesh.apply_scale(a.scale)
        if dst==".3mf": export_3mf(mesh,dest)
        else: mesh.export(dest,file_type=dst[1:])
    if not dest.is_file() or dest.stat().st_size==0: raise RuntimeError("No se generó archivo")
    print(dest.resolve())

if __name__=="__main__":
    sys.exit(main())
