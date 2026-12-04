# Orígenes, iframe y mensajes

Una URL Blob conserva el origen de su creador; `srcdoc` no aísla por sí mismo un iframe. No confiar contenido no confiable a esos mecanismos suponiendo que crean automáticamente otro origen o evitan CSP.

Para previews no confiables, definir primero qué código necesita ejecutarse. Si no se necesita JavaScript, no conceder `allow-scripts`. Si se requiere, evaluar un sandbox con capacidades mínimas y sin `allow-same-origin`, sin navegación superior, popups o formularios salvo necesidad justificada. Combinar `allow-scripts` y `allow-same-origin` con contenido del mismo origen puede inutilizar el aislamiento. El sandbox tampoco es por sí solo un bloqueo completo de comunicaciones salientes; controlar recursos/destinos según el caso.

En mensajes entre orígenes normales, validar `event.source`, comparar `event.origin` completo contra una lista exacta y comprobar tipo/esquema/tamaño de `event.data`. No validar dominios con `includes`, prefijos ni sufijos ingenuos. Enviar a un `targetOrigin` exacto.

Un sandbox de origen opaco puede emitir origin `null`; aceptar cualquier mensaje `null` no autentica al remitente. Vincular el canal a la referencia conocida del iframe y a un protocolo limitado. Cuando haga falta enviar al origen opaco con `*`, no incluir secretos; un `MessageChannel` vinculado puede acotar el intercambio, pero no convierte al hijo en confiable. No exponer operaciones privilegiadas genéricas.

Esta guía cubre páginas web. No copiar este diseño a extensiones Chrome sin revisar su `manifest.sandbox`, CSP y permisos específicos; el pack de extensiones de upstream no forma parte de esta skill.

## Procedencia

Adaptación resumida al español con cambios editoriales y de seguridad. Fuentes fijadas:

- [validate-origins.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/security/validate-origins.md)
- [security.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/security/security.md)

Contenido adaptado bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Atribución completa en [procedencia](../procedencia.md).
