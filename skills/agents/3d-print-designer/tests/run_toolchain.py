"""Pruebas locales reales de motores CAD, laminadores y autointersecciones. No imprime."""
import argparse,json,os,subprocess,sys,time,traceback,shutil
from pathlib import Path
from datetime import datetime,timezone
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--skill',type=Path,required=True);p.add_argument('--examples-run',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
a=p.parse_args();sys.path.insert(0,str(a.skill/'scripts'))
from common import load_mesh,mesh_report,write_json,write_new
from detect_tools import detect, probe
from resolve_slicer_profiles import resolve
from estimate_print import parse_slicer_project
from slice_local import validate_profiles
from check_self_intersections import check
import trimesh,numpy as np
out=a.output;out.mkdir(parents=True,exist_ok=False);cases=[]

def command(args,log,env=None,expected=0,timeout=240):
 r=subprocess.run(list(map(str,args)),capture_output=True,text=True,input='',env=env,timeout=timeout)
 log.parent.mkdir(parents=True,exist_ok=True);log.write_text(r.stdout+'\n'+r.stderr)
 if r.returncode!=expected:raise AssertionError(f'{args[0]} exit={r.returncode}; log={log}; {r.stderr[-900:]}')
 return r

def case(name,fn):
 t=time.monotonic()
 try: details=fn();item={'name':name,'status':'passed','seconds':round(time.monotonic()-t,3),'details':details}
 except Exception as exc:item={'name':name,'status':'failed','seconds':round(time.monotonic()-t,3),'error':str(exc),'trace':traceback.format_exc()}
 cases.append(item);print(item['status'],name,flush=True)
 (out/'progress.json').write_text(json.dumps(cases,indent=2))

def valid(stl):
 mesh=load_mesh(stl);r=mesh_report(mesh);assert not r['critical_failures'],r
 return mesh

model_files=[]
for folder in ['cube','bracket','enclosure','gear','cable','assembly']:
 model_files.extend(sorted((a.examples_run/folder/'rev-001/models').glob('*.stl')))
model_files.append(a.examples_run/'photo-fixture/reconstruction/reconstruccion.stl')
assert len(model_files)==9 and all(p.is_file() for p in model_files),model_files

def inventory():
 inv=detect();write_json(out/'tools.json',inv)
 assert all(inv['tools'][name]['available'] and inv['tools'][name].get('operational') for name in ['openscad','blender','freecad','bambu','orca'])
 return {key:{'path':v['path'],'operational':v.get('operational')} for key,v in inv['tools'].items()}
case('01_inventario_y_CLI_cinco_aplicaciones',inventory)

def scad():
 folder=out/'openscad';folder.mkdir()
 command(['/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD','-o',folder/'pieza.stl',a.skill/'assets/templates/openscad-bracket.scad'],folder/'execution.log')
 m=valid(folder/'pieza.stl');assert np.allclose(m.extents,[30,20,8],atol=.02)
 shutil.copyfile(a.skill/'assets/templates/openscad-bracket.scad',folder/'source.scad')
 return {'extents_mm':m.extents.tolist(),'volume_mm3':float(m.volume)}
case('02_OpenSCAD_parametrico_a_STL',scad)

def blender():
 command(['/Applications/Blender.app/Contents/MacOS/Blender','--background','--python',a.skill/'assets/templates/blender-organic.py','--',out/'blender/model'],out/'blender/execution.log')
 folder=out/'blender/model';m=valid(folder/'figura.stl')
 assert (folder/'figura.blend').stat().st_size>0 and (folder/'figura.png').stat().st_size>0
 assert np.isclose(m.extents[2],32,atol=.01)
 return {'extents_mm':m.extents.tolist(),'native_blend':True,'cycles_cpu_render':True}
case('03_Blender_organico_BLEND_STL_OBJ_render',blender)

def freecad():
 env=os.environ.copy();env['PRINT_DESIGN_OUTPUT']=str(out/'freecad/model');env['QT_QPA_PLATFORM']='offscreen'
 r=command(['/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd','--user-cfg',out/'freecad/user.cfg',a.skill/'assets/templates/freecad-parametric.py'],out/'freecad/execution.log',env=env)
 assert 'FREECAD_NATIVE_TEST_PASSED' in r.stdout
 folder=out/'freecad/model';m=valid(folder/'refaccion.stl');report=json.loads((folder/'cad-report.json').read_text())
 assert np.allclose(m.extents,[30,20,8],atol=.02)
 assert abs(m.volume-report['volume_mm3'])/report['volume_mm3']<.01
 return {'native_document_reopened':True,'parametric_history_preserved':True,'brep_valid':report['brep_valid'],'volume_mm3':report['volume_mm3']}
case('04_FreeCAD_FCStd_STEP_STL_reapertura',freecad)

def self_intersections():
 details={}
 for index,path in enumerate(model_files+[out/'openscad/pieza.stl',out/'blender/model/figura.stl',out/'freecad/model/refaccion.stl']):
  r=check(load_mesh(path));assert r['status']=='passed',(path,r);details[str(path)]=r
 cross=trimesh.util.concatenate([trimesh.creation.box(),trimesh.creation.box().apply_translation([.3,.3,.3])])
 result=check(cross);assert result['status']=='failed' and result['intersecting_faces']>0
 folder=out/'self-intersections';folder.mkdir();cross.export(folder/'intersecting.stl')
 command([sys.executable,a.skill/'scripts/validate_mesh.py',folder/'intersecting.stl','--self-intersections','--expected-components','2','--output',folder/'validation.json'],folder/'cli.log',expected=2)
 report=json.loads((folder/'validation.json').read_text());assert 'self_intersections' in report['critical_failures']
 write_json(folder/'report.json',{'positive_models':details,'known_intersection_negative':result})
 return {'valid_models_checked':len(details),'negative_detected_faces':result['intersecting_faces'],'validator_cli_rejects':True}
case('05_autointersecciones_modelos_y_negativo',self_intersections)

def profiles(vendor,folder):
 evidence={};folder.mkdir(parents=True)
 for category,name in [('machine','Bambu Lab P1S 0.4 nozzle'),('process','0.20mm Standard @BBL X1C'),('filament','Generic PLA')]:
  data=resolve(vendor,category,name,evidence=evidence)
  if category=='process':data['curr_bed_type']='Textured PEI Plate'
  write_json(folder/f'{category}.json',data)
 validate_profiles([folder/'machine.json',folder/'process.json',folder/'filament.json'],.4,'PLA')
 write_json(folder/'provenance.json',evidence)
 return folder

def slice_models(tool,paths):
 app={'bambu':'BambuStudio','orca':'OrcaSlicer'}[tool]
 exe=Path('/Applications')/(app+'.app')/'Contents/MacOS'/app
 vendor=exe.parents[1]/'Resources/profiles/BBL'
 if tool=='orca' and not any((vendor/'machine').glob('*.json')):
  if 'OrcaSlicer-2.5.3' not in probe(exe,'--help').get('text',''):raise ValueError('Actualizar cache de perfiles para esta versión de Orca')
  vendor=a.skill/'assets/profiles/orca-2.5.3/BBL'
 pf=profiles(vendor,out/tool/'profiles');results=[]
 for index,path in enumerate(paths,1):
  target=out/tool/f'{index:02d}-{path.stem}'
  command([sys.executable,a.skill/'scripts/slice_local.py',path,'--executable',exe,'--machine',pf/'machine.json','--process',pf/'process.json','--filament',pf/'filament.json','--nozzle','.4','--material','PLA','--output-dir',target,'--confirm-profiles-reviewed'],out/tool/f'{index:02d}-execution.log',timeout=180)
  result=parse_slicer_project(target/'laminado.3mf')
  assert result['metrics']['time_seconds']>0 and result['metrics']['filament_g']>0,result
  write_json(target/'real-estimate.json',result)
  results.append({'model':str(path),'project':str(target/'laminado.3mf'),'metrics':result['metrics']})
 return {'models_sliced':len(results),'results':results,'printer':'Bambu Lab P1S','nozzle_mm':.4,'material':'PLA','bed':'Textured PEI Plate','sent_to_printer':False}
case('06_Bambu_Studio_laminado_nueve_piezas',lambda:slice_models('bambu',model_files))
case('07_OrcaSlicer_laminado_alternativo',lambda:slice_models('orca',model_files[:2]))

def guards():
 folder=out/'guard-tests';folder.mkdir()
 import zipfile
 with zipfile.ZipFile(folder/'geometry-only.3mf','w') as z:z.writestr('3D/3dmodel.model','<model/>')
 try:parse_slicer_project(folder/'geometry-only.3mf')
 except ValueError:pass
 else:raise AssertionError('3MF geométrico aceptado como laminado')
 pf=out/'bambu/profiles';process=json.loads((pf/'process.json').read_text());process['compatible_printers']=['Other Printer'];write_json(folder/'incompatible.json',process)
 try:validate_profiles([pf/'machine.json',folder/'incompatible.json',pf/'filament.json'],.4,'PLA')
 except ValueError:pass
 else:raise AssertionError('Perfil incompatible aceptado')
 return {'geometry_3mf_not_sliced':True,'incompatible_profile_rejected':True,'no_printer_jobs_sent':True}
case('08_controles_perfiles_y_metricas',guards)
report={'generated_utc':datetime.now(timezone.utc).isoformat(),'cases':cases,'passed':sum(c['status']=='passed' for c in cases),'failed':sum(c['status']=='failed' for c in cases),
        'not_run':['physical_printing_and_fit','dimensional_accuracy_from_real_camera','multi_view_photogrammetry','AMS_physical_feeding_and_color_change'],'printer_jobs_sent':False}
write_json(out/'toolchain-report.json',report)
lines=['# Pruebas ampliadas de la skill',f"\nAprobadas: {report['passed']}; fallidas: {report['failed']}."]
for c in cases:
 lines.extend(['\n## '+c['name'],f"Estado: {c['status']}. Tiempo: {c['seconds']} s."])
 if 'error' in c:lines.append(c['error'])
 if c.get('details',{}).get('results'):
  lines.extend(['','|Modelo|Tiempo total (s)|Filamento (g)|','|---|---:|---:|'])
  for item in c['details']['results']:lines.append(f"|{Path(item['model']).name}|{item['metrics']['time_seconds']}|{item['metrics']['filament_g']}|")
lines+=['\n## Pendientes físicos y de datos']+['- '+v for v in report['not_run']]
lines+=['\nLos tiempos/masas son predicciones reales del laminador, no mediciones de impresión. No se enviaron trabajos a una impresora. OpenSCAD utiliza RC oficial para Apple Silicon.']
write_new(out/'toolchain-report.md','\n'.join(lines)+'\n')
sys.exit(1 if report['failed'] else 0)
