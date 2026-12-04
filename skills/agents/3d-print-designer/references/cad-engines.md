# Motores y dependencias

|Solicitud|Motor|Fuente editable|
|---|---|---|
|Paramétricos geométricos|OpenSCAD/CadQuery|SCAD/Python|
|Mecánica precisa/ensambles|CadQuery/FreeCAD|Python/FCStd + STEP|
|Planos/edición gráfica|FreeCAD TechDraw|FCStd + PDF/SVG/DXF|
|Orgánicos/esculturas|Blender|BLEND + malla|
|Análisis/reparación|Trimesh|Copia + reporte|
|Siluetas/fotos|OpenCV + CAD|Escala y contorno editable|

Detector: PATH, aplicaciones macOS y ubicaciones comunes Windows. Para AppImage o instalaciones personalizadas usar `--paths rutas.json` con claves openscad/blender/freecad/bambu/orca. Ausencia en inventario no demuestra ausencia de todos los discos. Solo consultar ejecutables de confianza.

Instalar únicamente con autorización, en entorno aislado. Python 3.12 recomendado: macOS/Linux `python3.12 -m venv .venv`, Windows `py -3.12 -m venv .venv`; luego Python del venv con `-m pip install -r requirements.txt`. Si falta Python o rueda compatible de CadQuery, seguir [guía oficial](https://cadquery.readthedocs.io/en/stable/installation.html), sin modificar el Python del SO. [Exportadores CadQuery](https://cadquery.readthedocs.io/en/stable/importexport.html): STEP conserva BRep; Python conserva parámetros.

Opcionales oficiales: [OpenSCAD](https://openscad.org/downloads.html), [Blender](https://www.blender.org/download/), [FreeCAD](https://www.freecad.org/downloads.php). No instalarlos si CadQuery ya resuelve el diseño. Consultar API/CLI de la versión real.

Blender: script revisado con --background --python, guardar BLEND y exportar según API instalada. FreeCAD: usar Python propio, guardar FCStd y exportar BRep/TechDraw; no suponer FreeCAD en venv de CadQuery. Revisar macros/imports y no ejecutar scripts automáticos desconocidos.

## Validación local ampliada

Instalaciones comprobadas el 2026-12-04: Bambu Studio 2.9.2.62, OrcaSlicer 2.5.3, Blender 5.3.0, FreeCAD 26.3 y OpenSCAD 2026.11-RC1 (RC oficial nativa, no estable). En macOS FreeCAD ofrece freecadcmd en Contents/Resources/bin; no asumir Contents/MacOS/FreeCADCmd. Bambu/Orca imprimen identificación de versión en --help aunque --version salga con 254; una ruta existente no equivale a CLI operativa.

Para PyMeshLab macOS, si la lista de filtros está vacía, cargar el plugin libfilter_select.so del paquete instalado y comprobar el nombre exacto del filtro antes de ejecutar. Nunca registrar la ausencia del filtro como aprobación de autointersecciones.
