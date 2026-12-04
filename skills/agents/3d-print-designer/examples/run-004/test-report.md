# Reporte de pruebas reales

Aprobadas: 10. Fallidas: 0.

|Prueba|Estado|Segundos|
|---|---|---|
|01_cubo_20mm|passed|7.802|
|02_soporte_L_perforado|passed|3.891|
|03_gabinete_con_tapa|passed|5.276|
|04_engranaje_evolvente|passed|4.99|
|05_organizador_cables|passed|4.042|
|06_ensamble_holgura_configurable|passed|4.087|
|07_reconstruccion_desde_imagen_con_escala|passed|7.651|
|08_deteccion_y_reparacion_mallas|passed|2.414|
|09_volumen_P1S_excedido|passed|0.603|
|10_controles_seguridad_y_CLI|passed|26.048|

## Cobertura pendiente
- Motores CAD comprobados en la suite ampliada separada
- Laminado real comprobado en la suite ampliada separada
- physical printing
- multi-view photogrammetry
- dedicated self-intersection test
- full manufacturing drawings with feature annotations

Los STL/STEP se generaron y reimportaron realmente. 3MF contiene geometría sin perfiles. Imágenes sintéticas para probar medición, no precisión de una cámara. Los estimados no provienen de un laminador. Ver test-report.json para evidencia y errores.
