# Recursos externos y confianza

Preferir recursos ejecutables incluidos en el proceso de construcción aprobado y versiones fijadas en el archivo de bloqueo. Evitar URLs con etiquetas flotantes en producción. Cambiar un CDN por otro es cambiar un límite de confianza, no un detalle cosmético.

SRI permite comprobar bytes específicos de un script o stylesheet externo donde aplica; no demuestra que esos bytes sean seguros. Usar un hash real calculado para la versión exacta, nunca un marcador inventado. Para recursos de otro origen, configurar `crossorigin` y verificar que el servidor entregue CORS compatible; no borrar integridad solo porque falló la carga.

CSP debe restringir orígenes y tipos de recurso según el diseño. CORS no es una autorización de usuario ni impide que un cliente ajeno al navegador acceda a la API. `connect-src` es una defensa de conexiones en su ámbito, no un firewall completo ni permiso para omitir controles de servidor.

No introducir APIs experimentales de allowlist de conexiones como control único. Conservar controles conocidos y probar errores de red, redirecciones y alternativas. Un header Report-Only observa sin bloquear.

No incorporar telemetría, analítica, píxeles o SDKs por consultar una guía de rendimiento. Si el producto los requiere, su flujo y datos deben estar en el alcance explícito del proyecto. No enviar código privado para buscar versiones o avisos.

## Procedencia

Adaptación resumida al español con cambios editoriales y de seguridad. Fuentes fijadas:

- [secure-external-subresources.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/security/secure-external-subresources.md)
- [security.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/security/security.md)

Contenido adaptado bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Atribución completa en [procedencia](../procedencia.md).
