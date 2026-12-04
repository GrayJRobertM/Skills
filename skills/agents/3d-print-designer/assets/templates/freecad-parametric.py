"""Refacción paramétrica nativa FreeCAD. Ejecutar con freecadcmd y PRINT_DESIGN_OUTPUT."""
import FreeCAD as App
import Part,Mesh,TechDraw
import json,os
from pathlib import Path
out=Path(os.environ['PRINT_DESIGN_OUTPUT']);out.mkdir(parents=True,exist_ok=False)
width_mm=30.0
depth_mm=20.0
height_mm=8.0
hole_diameter_mm=6.0
doc=App.newDocument('Refaccion_parametrica')
body=doc.addObject('PartDesign::Body','Body')
base=body.newObject('PartDesign::AdditiveBox','Base')
base.Length=width_mm;base.Width=depth_mm;base.Height=height_mm
doc.recompute()
hole=body.newObject('PartDesign::SubtractiveCylinder','Hole')
hole.Radius=hole_diameter_mm/2;hole.Height=height_mm
hole.Placement.Base=App.Vector(width_mm/2,depth_mm/2,0)
doc.recompute()
assert not body.Shape.isNull() and body.Shape.isValid()
assert abs(body.Shape.Volume-(width_mm*depth_mm*height_mm-3.141592653589793*(hole_diameter_mm/2)**2*height_mm))<0.001
base.Visibility=False
body.Tip=hole
doc.recompute()
doc.saveAs(str(out/'refaccion.FCStd'))
Part.export([body],str(out/'refaccion.step'))
Mesh.export([body],str(out/'refaccion.stl'))
# Exact BRep projection; unlike triangulated mesh, curves remain CAD curves.
svg=TechDraw.projectToSVG(body.Shape,App.Vector(0,0,1))
(out/'proyeccion-cad.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="160mm" height="120mm" viewBox="-5 {-depth_mm-5} {width_mm+10} {depth_mm+10}">'+svg+'</svg>')
(out/'cad-report.json').write_text(json.dumps({'brep_valid':body.Shape.isValid(),'volume_mm3':body.Shape.Volume,'parameters':{'width_mm':width_mm,'depth_mm':depth_mm,'height_mm':height_mm,'hole_diameter_mm':hole_diameter_mm},'version':App.Version(),'history':['PartDesign AdditiveBox','PartDesign SubtractiveCylinder']},indent=2))
App.closeDocument(doc.Name)
# Reopen the native document and verify persistent parameter/history values.
reopened=App.openDocument(str(out/'refaccion.FCStd'))
assert abs(reopened.getObject('Base').Length.Value-width_mm)<1e-9
assert abs(reopened.getObject('Hole').Radius.Value-hole_diameter_mm/2)<1e-9
assert reopened.getObject('Body').Shape.isValid()
App.closeDocument(reopened.Name)
print('FREECAD_NATIVE_TEST_PASSED',flush=True)
