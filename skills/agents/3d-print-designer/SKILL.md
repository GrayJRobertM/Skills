---
name: 3d-print-designer
description: Diseñar, reconstruir y modificar piezas CAD o mallas para impresión 3D desde lenguaje natural, fotografías, bocetos, planos o modelos existentes. Genera geometría paramétrica, exportaciones, vistas y validación local, con Bambu Lab P1S como impresora predeterminada.
---

# 3D Print Designer

Trabajar en español y mm. Predeterminados: Bambu Lab P1S FDM, volumen nominal 256 × 256 × 256 mm, boquilla 0.4 mm, Bambu Studio; alternativa OrcaSlicer. Confirmar hardware real cuando afecte material o perfiles. Procesamiento local, sin API obligatoria.

## Inicio y motor

Interpretar requisitos y separar medidas verificadas, estimadas e inferidas en requirements.json. Preguntar solo por interfaces críticas, cargas/ambiente, escala o espesores ocultos indispensables. Usar supuestos configurables para decisiones reversibles, sin inventar medidas críticas. Para fotos/planos leer [ingeniería inversa](references/reverse-engineering.md).

Ejecutar `python scripts/detect_tools.py --kind mechanical --output <ruta-nueva>/tools.json` con el Python del entorno de la skill. El detector consulta herramientas, versiones y ayuda; `--paths` admite rutas explícitas de confianza. Según [motores CAD](references/cad-engines.md), elegir OpenSCAD para paramétricos geométricos; CadQuery para precisión/ensambles; FreeCAD para edición/planos; Blender para orgánicos; Trimesh para mallas y OpenCV para fotos. La selección automática recomienda solo motores disponibles; verificar su capacidad. No sustituir un motor orgánico ausente por un resultado supuestamente equivalente.

Si falta una dependencia, explicar procedimiento para el SO y pedir autorización antes de instalar. No simular ejecuciones/exportaciones. Ver [instalación y uso](README.md). No iniciar servicios en segundo plano.

## Diseñar y conservar

Crear revisión con `scripts/create_project.py <nombre> --root <destino>` y conservar ruta impresa. Registrar requisitos y parámetros; `printing/print-settings.json` contiene recomendaciones, no un perfil de laminador. Cada revisión preserva las anteriores. Mantener originales; las salidas existentes no se sobrescriben.

Generar fuente paramétrica con nombres descriptivos: dimensiones, diámetros, paredes, radios, tornillos, distancias entre agujeros, holguras y número de piezas según corresponda. `scripts/build_model.py <cube|bracket|enclosure|gear|cable|assembly|photo> --project <revision> --parameters <json>` genera STL/STEP/Python editables con CadQuery. Son plantillas funcionales, no un límite para nuevos diseños. Para otras piezas escribir fuente con el motor elegido. Revisar código importado antes de ejecutarlo. STEP conserva BRep, pero no historial paramétrico: conservar Python/SCAD/FCStd/BLEND original.

Preferir modificar fuente o BRep existente. En mallas usar copia y explicar pérdida de precisión si se reconstruyen superficies; no convertir triángulos a un falso STEP de precisión. Para roscas, bisagras, presión, Print-in-Place, moldes, maquetas, logotipos y mecanismos consultar [reglas](references/design-rules.md) y [holguras](references/tolerances.md). El engranaje de ejemplo usa evolvente discretizada y raíz simplificada: comprobar interferencia, socavado y contacto antes de uso mecánico real.

Consultar [P1S](references/bambu-p1s.md) y [materiales](references/material-guide.md) antes de recomendar filamento/AMS/hardware. No asumir compatibilidad de toda una familia de polímeros. Para cargas importantes o aplicaciones críticas identificar pruebas físicas y validación profesional necesarias.

## Validar geometría real

1. `scripts/validate_mesh.py <stl> --output <reporte.json> --margin 5`: ajustar componentes esperados, unidades y cama. Salida 2: errores críticos; 1: ejecución incompleta. `requires_review` NO significa listo para imprimir. Pruebas omitidas: `not_run`.
2. Revisar degeneración, duplicados, conexiones por arista/vértice, cierre, orientación, volumen, componentes y cotas. Manifold no descarta autointersecciones. Usar `validate_mesh.py --self-intersections` si está instalado PyMeshLab; carga explícitamente su plugin local de selección si falla la autodetección. Si no se ejecuta, mantener la prueba pendiente, sin sustituirla por manifold. `scripts/analyze_geometry.py <stl> --output <json> --sample-thickness` analiza voladizos y espesor local por rayos, sin probar mínimo global. Revisar paredes nominales CAD, puentes, contracción, apoyos y esfuerzos.
3. `scripts/repair_mesh.py <stl> --output <copia.stl> --report <json>` elimina duplicados/degenerados y corrige orientación preservando original. No rellena huecos ni remalla automáticamente. Comparar volumen/cotas y revalidar; grandes huecos y autointersecciones requieren revisar intención.
4. Elegir orientación considerando cargas, anisotropía, soportes y adhesión. Comprobar margen, brim, torre de purga y exclusiones del perfil; caber nominalmente no garantiza caber en área útil. Dividir piezas grandes con uniones y cupones.
5. `scripts/render_preview.py <stl> --output-dir <renders>` produce PNG de geometría real con cotas envolventes y seis vistas disponibles. Generar sección/explosionado con geometría real cuando corresponda. No usar imágenes de IA como representación de un CAD construido.
6. `scripts/technical_drawing.py <stl> --output-dir <planos> --parameters <json> --project <nombre> --revision <rev> --material <material>` produce plano general PDF/SVG. Añadir cotas de detalle, radios, datums, tolerancias y BOM con FreeCAD/TechDraw u otro CAD cuando sean necesarios; el plano general de malla no los certifica.

## Exportar y estimar

`scripts/export_model.py <entrada> --output <salida>` exporta STL/OBJ/PLY/3MF desde mallas y STEP/STP/STL/3MF desde STEP. OpenSCAD requiere `--trusted-source` tras revisión. Usar exportadores nativos para FCStd/BLEND/SCAD y DXF/SVG CAD. Un 3MF geométrico no contiene perfiles ni asignación AMS comprobada. Conservar cuerpos por color, configurar filamentos en el laminador y validar piezas/ensamble con holguras y colisiones.

Leer [integración con laminadores](references/slicer-integration.md). `scripts/resolve_slicer_profiles.py --vendor-root <recursos/profiles/BBL> --output-dir <nueva-carpeta>` expande inherits/include desde recursos oficiales locales, registra hashes y comprueba compatibilidad. `scripts/slice_local.py` consulta ayuda/versión, verifica P1S/boquilla/material y exige perfiles completos revisados, incluidos G-code de inicio/fin y placa. Usa datadir temporal si la CLI lo admite. No generar G-code ejecutable sin comprobar esos datos. No enviar trabajos automáticamente a la impresora.

Sin laminador usar `scripts/estimate_print.py <stl> --output <json> --price-kg-mxn <precio> --power-watts <potencia> --kwh-mxn <tarifa>`. Es aproximación geométrica; soportes y purga son supuestos explícitos. `--gcode-metadata` lee métricas reconocidas de G-code existente sin ejecutarlo; `--slicer-project-metadata` lee el G-code dentro de un 3MF laminado, con límite de descompresión, sin extraer ni ejecutar. Priorizar tiempo total informado sobre tiempo de modelo; soportes/purga separados permanecen ausentes si no hay métricas. No confundir aproximación con resultado real del laminador, ni prometer resistencia o tiempos precisos.

## Entregar

Entregar vínculos a fuente editable, formatos realmente generados, renders, planos pertinentes, reportes y parámetros de impresión. Explicar material, orientación, tolerancias, supuestos, estado de cada prueba y pendientes. No declarar listo para imprimir con errores críticos o revisiones esenciales pendientes. Verificar cambios con `tests/run_functional.py --output <carpeta-nueva>`: ejemplos reales y reporte; imagen de prueba sintética, sin validar precisión de una cámara ni impresión física.

Para comprobar motores instalados y laminado usar `tests/run_toolchain.py --skill <skill> --examples-run <suite-funcional-generada> --output <carpeta-nueva>`. Fuentes nativas revisables en assets/templates. Las pruebas físicas, AMS y precisión con cámaras reales necesitan equipo/datos; no se consideran cubiertas por estas pruebas locales.
