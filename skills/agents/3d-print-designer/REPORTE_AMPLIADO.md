# Instalación y pruebas ampliadas

Fecha: 2026-12-04, America/Mexico_City.

## Instalación

|Aplicación|Versión comprobada|Resultado|
|---|---|---|
|Bambu Studio|2.9.2.62|Instalada, hash y firma notarizada verificados|
|OrcaSlicer|2.5.3|Instalada, hash y firma notarizada verificados|
|OpenSCAD|2026.11-RC1 (candidata oficial Apple Silicon)|Instalada, hash y firma notarizada verificados|
|Blender|5.3.0|Instalada, hash y firma notarizada verificados|
|FreeCAD|26.3.0|Instalada, hash y firma notarizada verificados|

Entorno aislado activo: `/path/to/user/.local/share/codex-3d-print/venv`. Se preservó el entorno anterior. PyMeshLab 2025.7.post1 instalado. No se desactivaron controles de macOS ni se sobrescribieron otras aplicaciones.

## Regresión

10 casos aprobados, 0 fallidos: [reporte](examples/run-004/test-report.md). Los ejemplos y reportes se generaron en almacenamiento temporal local y se copiaron aquí; rutas JSON conservan origen real de ejecución.

## Motores CAD

OpenSCAD produjo un STL perforado válido. Blender produjo figura orgánica BLEND/STL/OBJ y render Cycles CPU real. FreeCAD guardó y reabrió un FCStd con historial PartDesign, comprobó parámetros y BRep y exportó STEP/STL/proyección SVG.

## Autointersecciones

PyMeshLab aprobó doce modelos correctos y detectó doce caras en el negativo de sólidos cruzados. La CLI de validación devolvió error crítico como correspondía. El muestreo de espesores no demuestra mínimo global.

## Laminado Bambu Studio

P1S, boquilla 0.4 mm, PLA genérico, capa 0.20 mm y placa PEI texturizada. Predicciones reales del laminador; ninguna impresión enviada.

|Modelo|Tiempo total (min:s)|Filamento (g)|
|---|---:|---:|
|modelo.stl|21:11|3.66|
|soporte.stl|30:53|6.10|
|base.stl|31:47|15.74|
|tapa.stl|17:37|6.48|
|engranaje.stl|17:02|4.76|
|organizador.stl|19:01|5.58|
|hembra.stl|14:51|2.99|
|macho.stl|16:45|3.09|
|reconstruccion.stl|10:29|2.08|

## Laminado OrcaSlicer

P1S, boquilla 0.4 mm, PLA genérico, capa 0.20 mm y placa PEI texturizada. Predicciones reales del laminador; ninguna impresión enviada.

|Modelo|Tiempo total (min:s)|Filamento (g)|
|---|---:|---:|
|modelo.stl|21:10|3.67|
|soporte.stl|30:53|6.10|

Orca 2.5.3 utiliza perfiles binarios OPC. Se usaron los JSON oficiales del mismo tag y commit, conservados con hashes y licencia en assets/profiles/orca-2.5.3. El primer intento fallido y la corrección se conservan en el reporte ampliado.

## Resultado global

18 grupos de comprobación aprobados (10 regresión + 8 ampliados); incluyen 11 laminados reales. [Detalle completo](examples/toolchain-001/toolchain-report.md).

## Pendientes

Impresión y ajustes físicos, alimentación/cambios AMS reales, precisión con fotografía física y fotogrametría multivista. Los planos generales no certifican un plano completo de fabricación de todas las piezas. Los tiempos/masas son predicciones del laminador, no mediciones de una impresión terminada.

## Fuentes oficiales

- [Bambu Studio](https://github.com/bambulab/BambuStudio/releases/tag/v02.09.02.62)
- [OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer/releases/tag/v2.5.3)
- [OpenSCAD](https://openscad.org/downloads.html)
- [Blender](https://www.blender.org/download/)
- [FreeCAD](https://github.com/FreeCAD/FreeCAD/releases/tag/26.3)
- [Formato de perfiles Orca](https://github.com/OrcaSlicer/OrcaSlicer/blob/main/docs/HLSD/preset-cache.md)
