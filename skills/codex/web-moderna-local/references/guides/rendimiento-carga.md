# Prioridad de imágenes y carga

Identificar el candidato real a LCP antes de cambiar prioridades. No usar `loading=lazy` en la imagen principal visible que define LCP. Reservar `fetchpriority=high` para los recursos críticos demostrados: elevar todas las imágenes elimina su utilidad.

Dar dimensiones o relación de aspecto a imágenes y componentes diferidos para evitar saltos de layout. Para imágenes normales fuera de pantalla, `loading=lazy` suele ser suficiente; no añadir prioridad baja a todas, pues deben cargar oportunamente al acercarse al viewport.

Detectar capacidades antes de cargar una dependencia de compatibilidad ya aprobada por el proyecto. Esperar la carga antes de llamar la API. Dos imports estáticos hermanos no garantizan que uno espere el top-level await del otro; encadenar la inicialización dependiente explícitamente.

```js
async function iniciar() {
  if (typeof window === 'undefined') return;
  if (!('popover' in HTMLElement.prototype)) {
    // Elegir aquí la alternativa local del proyecto antes de iniciar su UI.
    activarAlternativaLocal();
  }
  iniciarInterfaz();
}
```

Las funciones del ejemplo son puntos de integración, no un polyfill incluido. Mantener versiones fijadas y evitar cargar ejecutables de CDN por conveniencia.

Medir LCP/CLS, solicitudes y bytes con la misma página, datos, dispositivo y condiciones de caché antes/después. Un atributo es una indicación al navegador, no una garantía de mejora.

## Procedencia

Adaptación resumida al español con cambios editoriales y de seguridad. Fuentes fijadas:

- [optimize-image-priority.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/performance/optimize-image-priority.md)
- [conditional-async-dependencies.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/performance/conditional-async-dependencies.md)

Contenido adaptado bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Atribución completa en [procedencia](../procedencia.md).
