# 3D Print Designer — manual en español

Skill local para Codex. Diseña y analiza geometría real para Bambu Lab P1S. No requiere cuentas, APIs ni suscripciones. Creada con skill-creator y revisada con auditar-seguridad-proyectos.

## Instalación global

La documentación oficial vigente sitúa las skills de usuario en `~/.agents/skills/`. Este equipo usa también skills históricas en `~/.codex/skills/`; no duplicar el mismo nombre en ambas. Véase [documentación oficial](https://developers.openai.com/codex/skills/). Fecha de consulta: 2026-12-04.

Descomprimir `skill.zip` en `~/.agents/skills/`, conservando la carpeta `3d-print-designer`. No sobrescribir una instalación existente: comparar o conservar una copia antes de actualizar. Para PowerShell usar `$env:USERPROFILE/.agents/skills`. La instalación de este equipo y su comprobación real quedan en `installation-report.json` junto al ZIP.

Para invocar: `$3d-print-designer diseña un soporte de 40 mm con agujeros de 5 mm para mi P1S`. Codex también puede seleccionarla automáticamente según la tarea. Si no aparece, reiniciar Codex y revisar el selector de skills. La estructura validada no demuestra por sí sola que la sesión activa haya recargado su inventario.

## Dependencias aisladas

Python 3.12 recomendado. macOS/Linux: `python3.12 -m venv .venv`; Windows: `py -3.12 -m venv .venv`. Con autorización, instalar `requirements.txt` con el Python del entorno y `-m pip install -r requirements.txt`. Consultar `requirements-lock.txt` para versiones transitivas probadas; las ruedas dependen del SO/arquitectura. No se empaqueta el entorno virtual: es voluminoso y no portable.

En este equipo: `/path/to/user/.local/share/codex-3d-print/venv/bin/python`. Usar ese ejecutable en los comandos siguientes en lugar de un Python del sistema sin dependencias. Para cachés bajo permisos restringidos, definir `MPLCONFIGDIR` y `XDG_CACHE_HOME` en una ruta escribible.

En este equipo se instalaron Bambu Studio 2.9.2.62, OrcaSlicer 2.5.3, Blender 5.3.0, FreeCAD 26.3 y OpenSCAD 2026.11-RC1. Hashes oficiales y firmas notarizadas comprobados; OpenSCAD es una versión candidata nativa para Apple Silicon. PyMeshLab 2025.7.post1 proporciona la prueba dedicada de autointersecciones. En otros equipos estas aplicaciones siguen siendo opcionales y requieren autorización para instalar. La CLI/API se comprueba según la versión real.

## Ejemplo completo

Desde la carpeta de la skill (rutas de salida a elección):

```sh
python scripts/detect_tools.py --kind mechanical --output /ruta/nueva/tools.json
python scripts/create_project.py soporte --root /ruta/disenos
python scripts/build_model.py bracket --project /ruta/disenos/soporte/rev-001 --parameters assets/templates/parameters-bracket.json
python scripts/validate_mesh.py /ruta/disenos/soporte/rev-001/models/soporte.stl --output /ruta/disenos/soporte/rev-001/validation/geometry-report.json --margin 5
python scripts/analyze_geometry.py /ruta/disenos/soporte/rev-001/models/soporte.stl --output /ruta/disenos/soporte/rev-001/validation/analysis.json --sample-thickness
python scripts/render_preview.py /ruta/disenos/soporte/rev-001/models/soporte.stl --output-dir /ruta/disenos/soporte/rev-001/renders
python scripts/export_model.py /ruta/disenos/soporte/rev-001/models/soporte.stl --output /ruta/disenos/soporte/rev-001/models/soporte.3mf
python scripts/technical_drawing.py /ruta/disenos/soporte/rev-001/models/soporte.stl --output-dir /ruta/disenos/soporte/rev-001/technical-drawings --project soporte --material PLA --parameters /ruta/disenos/soporte/rev-001/source/parameters.json --dxf
python scripts/estimate_print.py /ruta/disenos/soporte/rev-001/models/soporte.stl --output /ruta/disenos/soporte/rev-001/printing/estimate.json --price-kg-mxn 500 --power-watts 120 --kwh-mxn 3
```

Los precios/potencia del ejemplo son supuestos, no tarifas ni mediciones reales. No se declara listo para imprimir sin revisar pendientes del reporte y laminado.

## Uso y parámetros

- Plantillas: cube, bracket, enclosure, gear, cable, assembly, photo. Consultar `scripts/design_templates.py` para parámetros documentados; crear nuevos modelos mediante código del motor adecuado cuando estas plantillas no cubran la solicitud.
- Cambiar parámetros de fuente y crear otra revisión. Guardar STL/STEP y fuente Python; STEP no conserva historial paramétrico. Boquilla, material y ambiente también afectan el diseño.
- `reconstruct_photo.py --help`: silueta 2D con referencia de escala y espesor medido. El fixture fotográfico es sintético. Geometría oculta/multivista requiere reconstrucción asistida con más medidas o fotogrametría instalada.
- `render_preview.py --views isometrica frontal posterior lateral superior inferior`, `--section-z 5` para sección real, `--assembly otra.stl --explode-mm 30` para separación visual. Las piezas deben compartir un sistema de coordenadas correcto; el desplazamiento no calcula cómo ensamblarlas.
- `technical_drawing.py`: PDF/SVG general con envolvente/tabla de parámetros y BOM opcional. `--dxf` produce proyecciones con aristas de malla, no contornos listos para corte. Cotas de detalle y tolerancias anotadas requieren CAD/TechDraw; no se finge un plano de fabricación completo.
- `export_model.py`: STL/OBJ/PLY/3MF desde malla; STEP/STP/STL/3MF desde BRep STEP; SCAD exige revisión y OpenSCAD instalado. FCStd/BLEND requieren sus aplicaciones y exportación nativa; no se simulan.
- `repair_mesh.py`: copia conservadora; no rellena huecos ni promete reparar autointersecciones. Código de salida 2 tras validar/reparar indica errores críticos; 1 indica error de ejecución; 0 indica análisis completado sin fallas críticas ejecutadas, con posibles `not_run`.
- `estimate_print.py`: modo geométrico claramente aproximado; `--gcode-metadata` lee métricas de un G-code ya existente sin ejecutarlo.
- `slice_local.py`: requiere CLI compatible y perfiles completos revisados. Nunca envía a la impresora. Ver [integración](references/slicer-integration.md).

## Pruebas y cobertura

```sh
python tests/run_functional.py --output /ruta/nueva/pruebas
```

Genera modelos, reimporta STEP y 3MF, compara cotas/volumen, renderiza, exporta planos, prueba fotos con escala y controles negativos. Consultar `examples/run-004/test-report.md` y JSON, o el último reporte indicado en `REPORTES.md`. Las primeras ejecuciones se conservan como evidencia de correcciones.

Se añadieron pruebas reales de laminado Bambu/Orca, modelos nativos OpenSCAD/Blender/FreeCAD y autointersecciones; ver `examples/toolchain-001/toolchain-report.md` para resultados exactos. No se ejecutó impresión física. El espesor sigue siendo muestreo local, no mínimo global. BRep válido y manifold son necesarios pero insuficientes para aprobar fabricación. No se garantiza precisión desde fotos sin escala ni resistencia sin ensayos/cargas.

## Actualizar y empaquetar

Modificar fuente, ejecutar pruebas a carpeta nueva, validar con quick_validate.py de skill-creator y revisar cambios de seguridad. Crear ZIP de la carpeta, excluyendo `__pycache__`, entornos y ejecuciones fallidas; conservar un reporte vigente y modelos de ejemplo. Desplegar actualización global solo tras comparar con versión existente. No sobrescribir otras skills.

Estructura: SKILL.md, agents/openai.yaml, scripts, references, assets/templates, assets/profiles, tests, examples, requirements y este manual. Los perfiles incluidos son recomendaciones explícitas, no perfiles válidos para laminador. No hay conectores, telemetría, suscripciones ni envío de diseños externos en los scripts.

## Pruebas de herramientas instaladas

```sh
python tests/run_toolchain.py --skill /ruta/3d-print-designer --examples-run /ruta/3d-print-designer/examples/run-004 --output /ruta/nueva/pruebas-motores
```

La suite usa perfiles oficiales locales, resuelve inherits/include, lamina modelos reales y lee métricas desde el 3MF laminado. No envía trabajos a la impresora. `estimate_print.py proyecto.3mf --slicer-project-metadata --output metricas.json` distingue tiempo total de tiempo de modelo. `validate_mesh.py pieza.stl --self-intersections --output reporte.json` activa el filtro dedicado PyMeshLab; se probó con sólidos correctos y otros que se cruzan.

Las plantillas nativas de Blender, FreeCAD y OpenSCAD están en assets/templates; son fuentes revisables y editables. FreeCAD conserva historial PartDesign y se prueba guardando/reabriendo FCStd; Blender genera BLEND/STL/OBJ y render Cycles CPU.

En macOS con Documents bajo demanda, mantener Python/venv fuera de carpetas sincronizadas. Para desarrollo definir `PYTHONPYCACHEPREFIX=/private/tmp/codex-3d-pycache` y cachés gráficas en rutas locales; usar la instalación global para ejecución habitual. No interpretar un proceso sin salida como una prueba aprobada: comprobar reportes y archivos reales.
