"""Medir silueta plana con escala coplanar y extruir su contorno; no recupera profundidad oculta."""
import argparse
from pathlib import Path
import sys
from common import cli, positive, write_json, write_new

@cli
def main():
    import cv2
    import numpy as np
    import cadquery as cq
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path)
    p.add_argument("--scale-pixels",type=positive,required=True,help="Longitud en píxeles de referencia coplanar")
    p.add_argument("--scale-mm",type=positive,required=True)
    p.add_argument("--thickness",type=positive,required=True,help="Espesor medido por usuario, no inferido de imagen")
    p.add_argument("--output-dir",type=Path,required=True)
    p.add_argument("--threshold",type=int,default=128)
    p.add_argument("--light-object",action="store_true")
    p.add_argument("--roi",nargs=4,type=int,metavar=("X","Y","W","H"),help="Recortar objeto para excluir regla y otros objetos")
    p.add_argument("--simplify-pixels",type=positive,default=1)
    a=p.parse_args()
    if not 0<=a.threshold<=255: p.error("Umbral 0–255")
    if a.input.stat().st_size>30*1024*1024: raise ValueError("Imagen mayor a 30 MiB")
    # Pillow inspects dimensions before OpenCV decodes to bound decompression memory.
    from PIL import Image
    with Image.open(a.input) as im:
        if im.width*im.height>40_000_000: raise ValueError("Imagen mayor a 40 megapíxeles")
    image=cv2.imread(str(a.input),cv2.IMREAD_GRAYSCALE)
    if image is None: raise ValueError("No se pudo leer la imagen")
    if a.roi:
        x,y,w,h=a.roi
        if min(x,y)<0 or min(w,h)<=0 or x+w>image.shape[1] or y+h>image.shape[0]: raise ValueError("ROI fuera de imagen")
        image=image[y:y+h,x:x+w]
    _,mask=cv2.threshold(image,a.threshold,255,cv2.THRESH_BINARY if a.light_object else cv2.THRESH_BINARY_INV)
    contours,hierarchy=cv2.findContours(mask,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE)
    if not contours: raise ValueError("Sin contorno; ajustar umbral/ROI")
    index=max(range(len(contours)),key=lambda i: cv2.contourArea(contours[i]) if hierarchy[0][i][3]<0 else -1)
    contour=cv2.approxPolyDP(contours[index],a.simplify_pixels,True).reshape(-1,2)
    factor=a.scale_mm/a.scale_pixels
    minimum=contour.min(axis=0)
    def points(c): return [((float(x)-minimum[0])*factor, -(float(y)-minimum[1])*factor) for x,y in c]
    outer=points(contour)
    shape=cq.Workplane("XY").polyline(outer).close().extrude(a.thickness)
    holes=[]
    child=hierarchy[0][index][2]
    while child>=0:
        c=cv2.approxPolyDP(contours[child],a.simplify_pixels,True).reshape(-1,2)
        coords=points(c)
        if len(coords)>=3:
            shape=shape.cut(cq.Workplane("XY").polyline(coords).close().extrude(a.thickness))
            holes.append(coords)
        child=hierarchy[0][child][0]
    if not shape.val().isValid(): raise ValueError("Contorno produjo BRep inválido")
    a.output_dir.mkdir(parents=True,exist_ok=False)
    cq.exporters.export(shape,str(a.output_dir/"reconstruccion.stl"),exportType="STL")
    cq.exporters.export(shape,str(a.output_dir/"reconstruccion.step"),exportType="STEP")
    data={"outer_mm":outer,"holes_mm":holes,"thickness_mm":a.thickness,"scale_mm_per_pixel":factor,
          "dimensions_verified":{"reference_mm":a.scale_mm,"thickness_mm":a.thickness},
          "dimensions_estimated":{"width_mm":float(np.ptp(contour[:,0]))*factor,"depth_mm":float(np.ptp(contour[:,1]))*factor},
          "dimensions_inferred":["silueta plana, cámara perpendicular, escala coplanar, paredes verticales"],
          "limits":"No fotogrametría. Perspectiva, distorsión, umbral y escala afectan precisión. No confirma agujeros ocultos."}
    write_json(a.output_dir/"parameters.json",data)
    write_new(a.output_dir/"model.py",'''"""Recrear en CadQuery; editar parámetros y exportar a otra revisión."""
import json
from pathlib import Path
import cadquery as cq
p=json.loads(Path(__file__).with_name("parameters.json").read_text())
result=cq.Workplane("XY").polyline(p["outer_mm"]).close().extrude(p["thickness_mm"])
for hole in p["holes_mm"]:
    result=result.cut(cq.Workplane("XY").polyline(hole).close().extrude(p["thickness_mm"]))
''')
    print(a.output_dir.resolve())

if __name__=="__main__":
    sys.exit(main())
