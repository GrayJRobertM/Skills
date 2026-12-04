# Compatibilidad y mejora progresiva

Esta colección es una instantánea editorial, no datos actualizados de compatibilidad. No deducir soporte por la fecha de publicación de una guía o por el hecho de que un compilador acepte la sintaxis.

Partir de la política existente del proyecto. Detectar propiedades en su interfaz (`HTMLElement.prototype` para popover, por ejemplo), no en un objeto global arbitrario. En SSR, comprobar el entorno antes de acceder a esa interfaz.

Distinguir tres cosas: sintaxis reconocida, API presente y comportamiento necesario. Para funcionalidades con soporte parcial, un `CSS.supports` positivo puede no demostrar una transición o interacción concreta. Probar en los navegadores objetivo o conservar una alternativa sin esa dependencia.

Una alternativa funcional puede ser un layout sencillo o un botón explícito; no siempre necesita una dependencia nueva. Si se requiere polyfill, usar una versión revisada del proyecto y cargarla solo donde falta la capacidad. Esperar su inicialización antes de usarla y manejar la carga fallida.

No activar flags de navegador, Origin Trials ni políticas experimentales del proyecto para cumplir una tarea ordinaria. Si el usuario pide expresamente una API experimental, declarar su alcance y alternativa sin degradar controles de seguridad.

Consultar documentación oficial para afirmaciones actuales o dudas materiales, sin datos del proyecto en las consultas. Si no hay red, informar el límite de verificación y no presentar versiones mínimas históricas como un hecho vigente.

## Procedencia

Adaptación resumida al español con cambios editoriales y de seguridad. Fuentes fijadas:

- [conditional-async-dependencies.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/performance/conditional-async-dependencies.md)
- [size-aware-styling.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/css/size-aware-styling.md)

Contenido adaptado bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Atribución completa en [procedencia](../procedencia.md).
