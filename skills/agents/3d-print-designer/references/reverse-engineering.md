# Reconstrucción desde fotos, bocetos y planos

Separar dimensiones verificadas, estimadas e inferidas, con unidad, origen e incertidumbre. Pedir vista perpendicular al plano de interés y referencia coplanar confiable. Preguntar solo por dimensiones ocultas/interfaces críticas necesarias. Simetrías son hipótesis hasta verificarse.

`reconstruct_photo.py` usa OpenCV para una silueta plana de alto contraste, ROI sin regla, referencia píxeles/mm y espesor medido. Exporta STL, STEP, contorno/espesor editables y Python; detecta agujeros interiores. No es fotogrametría ni recupera caras ocultas. Perspectiva, distorsión de lente y umbral afectan precisión. Corregir perspectiva solo con suficientes correspondencias conocidas.

```sh
python scripts/reconstruct_photo.py foto.png --scale-pixels 400 --scale-mm 40 --thickness 3 --roi 80 80 450 240 --output-dir reconstruccion-nueva
```

Para objetos 3D usar vistas alineadas y medidas de profundidad; reconstruir con motor CAD o fotogrametría local si existe y se autorizó. Guardar referencias/calibración y explicar superficies no observadas. En planos prevalecen cotas explícitas sobre medir el PDF; resolver contradicciones. En mallas preservar original y no prometer recuperar historial CAD.

El fixture incluido es sintético: valida el procesamiento de una imagen con escala, no exactitud de cámara física.
