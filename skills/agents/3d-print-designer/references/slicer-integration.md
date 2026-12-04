# Laminado y estimaciones

Consultar --version y --help locales antes de automatizar: [CLI oficial Bambu Studio](https://github.com/bambulab/BambuStudio/wiki/Command-Line-Usage), [OrcaSlicer oficial](https://github.com/SoftFever/OrcaSlicer). La CLI requiere perfiles completos de máquina/proceso/filamento, no fragmentos con herencia sin resolver.

`slice_local.py` exige STL, ejecutable y perfiles revisados. Comprueba P1S, diámetro y material en campos explícitos, perfiles sin inherits y opciones CLI necesarias. Estas comprobaciones no validan todas las propiedades: revisar antes área/exclusiones, placa, temperaturas, G-code inicio/fin y compatibilidad del perfil. --confirm-profiles-reviewed documenta esa revisión; no autoriza enviar a impresora.

```sh
python scripts/slice_local.py pieza.stl --executable /ruta/BambuStudio --machine machine.json --process process.json --filament filament.json --nozzle 0.4 --material PLA --output-dir laminado-nuevo --confirm-profiles-reviewed
```

Si no hay CLI compatible, abrir modelos y guardar proyecto manualmente o entregar estimación aproximada. El 3MF Core de esta skill es geometría sin perfiles ni asignación AMS. La extensión no demuestra laminado.

`estimate_print.py modelo.stl --output estimado.json` usa volumen/superficie, relleno, densidad y flujo efectivo configurables. Soporte y purga son supuestos explícitos; potencia es media, no máxima de placa. Precio en MXN/kg y tarifa MXN/kWh opcionales. Total solo si existen costos necesarios; excluye fallas, mano de obra y depreciación. Capacidad por cama es cota de acomodo rectangular, pendiente de torre, brim y exclusiones.

`estimate_print.py archivo.gcode --gcode-metadata --output metricas.json` lee cabeceras reconocidas sin ejecutarlo. Métricas faltantes permanecen ausentes; no inferir soporte/purga de totales. Nunca presentar aproximaciones geométricas como datos reales del laminador.

## Automatización verificada en macOS

El resolver local de perfiles expande tanto inherits como include, verifica compatibilidad con el nombre exacto de máquina y registra SHA-256 de cada fuente. En el equipo de desarrollo se probó P1S 0.4, PLA genérico, proceso 0.20 mm estándar compatible y placa PEI texturizada; los resultados exactos están en el reporte ampliado. La ejecución usa configuración temporal mediante --datadir, sin cambiar preferencias habituales.

El parser de proyectos lee G-code dentro de 3MF sin descomprimir al sistema de archivos; limita tamaño comprimido/descomprimido. Rechaza 3MF geométrico como fuente de estimación. Tiempo total y masa son predicciones del laminador, no mediciones de impresora. No se deducen masas separadas de soporte o purga a partir de la masa total.
