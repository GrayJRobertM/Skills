# Formularios y errores accesibles

Conservar label visible, tipo de input y `autocomplete` correctos; el placeholder no sustituye el nombre. Para errores, el estado visual y `aria-invalid` deben reflejar la misma interacción. No anunciar campos vacíos como errores apenas se abre el formulario.

Enlazar con `aria-describedby` el error cuando realmente se muestre y conservar los IDs de ayuda existentes al añadir o retirar ese enlace. Un texto oculto referenciado por ARIA todavía puede ser anunciado: esconderlo visualmente no basta para retrasar el mensaje. Usar una región de anuncios apropiada para cambios; evitar convertir cada campo en una alarma.

Si se usa validación nativa, aprovechar el foco y los eventos que ya proporciona. Si se desactiva con `novalidate`, implementar el foco al primer error o a un resumen navegable. Las comprobaciones del cliente mejoran UX, pero el servidor debe volver a validar tipos, tamaños y autorización.

No convertir Enter en envío global en un textarea o control que necesita saltos de línea. Cuando exista un atajo de teclado de envío, ignorarlo durante composición IME (`event.isComposing`) y verificarlo con entradas de varios idiomas. No bloquear pegar contraseñas ni el gestor de credenciales.

Probar envío vacío, error corregido, ida y vuelta por teclado, datos conservados tras fallar y ausencia de mensajes duplicados. Las APIs de validación no sustituyen la sanitización de contenido que se vaya a insertar como HTML.

## Procedencia

Adaptación resumida al español con cambios editoriales y de seguridad. Fuentes fijadas:

- [accessible-error-announcement.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/accessibility/accessible-error-announcement.md)
- [ime-safe-enter-submit.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/forms/ime-safe-enter-submit.md)
- [validate-input-after-interaction.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/forms/validate-input-after-interaction.md)

Contenido adaptado bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Atribución completa en [procedencia](../procedencia.md).
