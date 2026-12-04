# Revisión de seguridad y eficiencia

La sección inicial conserva el estado anterior. La revisión ampliada del final describe la versión actual instalada y probada.

## Alcance

Skill local, scripts nuevos, modelos sintéticos, dependencias en venv autorizado y empaquetado/instalación sin sobrescribir. Se aplicó auditar-seguridad-proyectos al inicio, tras correcciones y antes de entrega. No se modificaron aplicaciones de Intranet ni producción.

## Controles comprobados

- Los subprocesos utilizan argumentos de lista, sin shell, y tienen timeout. Solo el flujo explícito de fuente SCAD revisada ejecuta fuente CAD; macros/Python/BLEND importados requieren revisión según la skill.
- Entradas de malla restringidas a STL/OBJ/PLY con límite 100 MiB y un millón de caras; OBJ no carga materiales externos. No se descomprimen proyectos no confiables. Fotos limitadas en bytes/píxeles antes de OpenCV.
- Rutas de proyecto rechazan traversal. Revisiones nuevas y salidas en modo exclusivo conservan archivos existentes. Pruebas negativas de sobrescritura y conservación del original aprobadas.
- Reparación no rellena agujeros ni remalla de forma silenciosa. Validación separa passed/failed/not_run y nunca produce ready_to_print=true automáticamente.
- CLI de laminado requiere perfiles completos identificados, ayuda local compatible y revisión explícita; no conecta ni manda trabajos a impresora.
- ZIP limita archivos al árbol de la skill, rechaza symlinks y excluye cachés, entornos y ejecuciones anteriores. Instalador rehúsa un destino existente; compara SHA-256 de cada copia.
- Scripts no contienen carga HTTP, APIs obligatorias, credenciales, secretos de ejemplo, telemetría ni tareas programadas.

## Hallazgos corregidos

Se añadió la dependencia opcional NetworkX/LXML requerida para reimportar 3MF en el entorno de prueba. Se adaptó OBJ a la estructura real del importador. Se deshabilitó reparación implícita al separar componentes durante validación, para no rellenar agujeros al analizar. Se suprimieron diagonales coplanares de triangulación en planos para mejorar su legibilidad.

## Límites

No hay comprobación dedicada de autointersecciones ni certificado de fabricación/seguridad mecánica. El muestreo de espesor no prueba mínimo global. Cavidades cerradas anidadas pueden requerir validar orientación de cada shell con CAD y revisión manual. Los perfiles del laminador y su G-code requieren revisión; la comprobación de campos no es una auditoría completa del perfil.

Versiones instaladas registradas en requirements-lock.txt; no se ejecutó una auditoría automatizada completa de avisos de terceros. Documentación primaria de CadQuery, Trimesh, Bambu y Codex consultada para contratos afectados; no se afirma ausencia absoluta de vulnerabilidades. No se instalaron motores de escritorio ausentes.

## Eficiencia

Se limitan tamaño de archivos, caras y muestras, y se cierran figuras/procesos. Los tiempos reales por caso quedan en test-report.json. No se afirma mejora de rendimiento por no existir medición comparativa antes/después.

## Revisión ampliada 2026-12-04

Se instalaron las cinco aplicaciones desde dominios/repositorios oficiales. Cada DMG coincidió con SHA-256 publicado y cada aplicación pasó codesign --verify --deep --strict y spctl: Notarized Developer ID. No se retiró cuarentena ni se desactivó Gatekeeper. No se sobrescribieron aplicaciones existentes. Instaladores temporales propios retirados después de comprobar copia/firma.

Se añadió resolución local de includes/inherits, verificación de compatibilidad de perfiles, configuración temporal del laminador y parser de métricas de 3MF con límite comprimido/descomprimido. Se probó rechazo de perfil incompatible y de 3MF solo geométrico como estimación laminada. No se enviaron trabajos. PyMeshLab detectó el negativo que se cruza y aprobó doce modelos correctos; la CLI marca error crítico cuando detecta intersecciones.

Orca 2.5.3 usa OPC binario. Se conservaron fuentes JSON oficiales del mismo tag y commit fijado, con procedencia/SHA-256/licencia; no se reinterpretó el binario ni se cambiaron perfiles del fabricante instalados. La suite exige versión coincidente para usar ese cache.

Las restricciones de sandbox sobre Qt y archivos dataless de Documents produjeron intentos fallidos/bloqueados, conservados en evidencia. Python/venv y cachés se situaron fuera de la carpeta sincronizada. No se afirma mejora porcentual de rendimiento: no hubo comparación controlada.

Pruebas aprobadas: 10 de regresión y 8 ampliadas, incluyendo 11 laminados. No se auditaron exhaustivamente avisos de terceros ni se hicieron ensayos físicos. La proyección CAD de FreeCAD conserva curvas exactas; los planos generales no sustituyen una documentación de fabricación de todos los detalles de cada pieza.
