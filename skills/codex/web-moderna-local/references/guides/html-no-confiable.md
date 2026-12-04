# HTML no confiable y XSS

Si el producto solo necesita mostrar texto, usar `textContent` o interpolación escapada del framework. Aceptar HTML es una decisión distinta: usar un sanitizador mantenido y aprobado con lista de elementos/atributos mínima. Eliminar etiquetas mediante regex no es un sanitizador.

Cuando se use `Element.setHTML()` o `Document.parseHTML()`, detectar su disponibilidad y mantener una alternativa sanitizadora equivalente para los navegadores objetivo. No cambiar a `setHTMLUnsafe`, `innerHTML` o una política que devuelva el input para conservar un efecto visual. Si no existe una alternativa segura, mostrar texto.

Mover los nodos sanitizados cuando la API lo permita. Evitar serializarlos y volver a analizarlos con otro sink: una segunda interpretación puede cambiar el contexto y reintroducir riesgos. No concatenar resultados escapados dentro de atributos sin comillas, URLs o código JavaScript; el escape de texto HTML no valida esos contextos.

Validar esquema y origen de enlaces por separado, con `new URL()` y una política explícita; no permitir `javascript:` por el hecho de que el texto esté escapado. Los controles del navegador no reemplazan la validación y sanitización de otros canales, como páginas del servidor o correo.

Probar entradas sintéticas con eventos, URLs peligrosas, SVG y HTML mal formado, además de contenido permitido. No copiar datos de usuarios ni secretos como fixtures. Nunca ejecutar los ejemplos hostiles fuera de un entorno de prueba aislado.

## Procedencia

Adaptación resumida al español con cambios editoriales y de seguridad. Fuentes fijadas:

- [sanitize-untrusted-html.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/security/sanitize-untrusted-html.md)
- [security.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/security/security.md)

Contenido adaptado bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Atribución completa en [procedencia](../procedencia.md).
