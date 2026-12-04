# Trusted Types y CSP

Trusted Types restringe sinks bajo una política del navegador; crear una política no sanitiza automáticamente. La función de `createHTML` debe delegar en un sanitizador real o producir solo texto seguro en el contexto correcto. Una política identidad neutraliza la intención de la protección.

Preferir una política nombrada y restringir sus nombres con CSP. No usar una política `default` permisiva para silenciar errores de integración. Un tinyfill puede conservar la llamada a la sanitización en navegadores sin soporte; no añade enforcement ni equivale a la política del navegador.

Introducir CSP según las integraciones reales. Report-Only permite diagnosticar pero NO bloquea ataques. No ampliar a comodines, `unsafe-eval` o scripts inline generales para evitar una regresión. Revisar frameworks y librerías que escriben en sinks antes de exigir enforcement.

Los endpoints de reportes pueden recibir URLs y otra información sensible. Mantener su destino, acceso y retención dentro del diseño autorizado; no enviar informes a un servicio nuevo como efecto implícito de esta guía.

Probar contenido permitido, payloads sintéticos bloqueados y la aplicación en navegadores sin Trusted Types. Mantener sanitización aunque la CSP sea ignorada. Los headers de una aplicación desplegada se cambian únicamente dentro del alcance autorizado, no por consultar esta skill.

## Procedencia

Adaptación resumida al español con cambios editoriales y de seguridad. Fuentes fijadas:

- [trusted-types.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/security/trusted-types.md)
- [security.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/security/security.md)

Contenido adaptado bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Atribución completa en [procedencia](../procedencia.md).
