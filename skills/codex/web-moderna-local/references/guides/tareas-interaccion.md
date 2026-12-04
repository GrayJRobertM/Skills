# Tareas largas e interacción

`scheduler.yield()` cede el hilo dentro de una tarea ya iniciada. `scheduler.postTask()` prioriza cuándo comienza una tarea; no convierte un callback pesado en trabajo no bloqueante. Para ambas necesidades, fragmentar el callback además de priorizarlo.

Detectar las APIs de forma separada. Si solo se necesita ceder y no existe `yield`, una promesa resuelta por `setTimeout(resolve,0)` puede servir como alternativa. `await Promise.resolve()` no es equivalente: continuar en microtareas puede seguir impidiendo pintar.

Usar presupuestos de tiempo ajustados por medición y comprobar cancelación entre lotes. Si un solo elemento consume demasiado tiempo, fragmentar su cálculo o llevarlo a un Worker; ceder después no elimina el bloqueo anterior.

Con `TaskController`, no fijar también una prioridad independiente si se necesita que `setPriority()` controle la del signal. Gestionar la promesa rechazada al cancelar. Un `setTimeout` alternativo no reproduce los niveles de prioridad ni la repriorización; describir esa diferencia.

Limitar trabajo concurrente y descartar resultados antiguos al cambiar de vista. En SSR, no acceder a `window`, `scheduler` o `TaskController` antes de confirmar el entorno cliente. Medir INP/tareas largas y errores sin registrar cuerpos de usuario.

## Procedencia

Adaptación resumida al español con cambios editoriales y de seguridad. Fuentes fijadas:

- [break-up-long-tasks.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/performance/break-up-long-tasks.md)
- [schedule-tasks-by-priority.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/performance/schedule-tasks-by-priority.md)

Contenido adaptado bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Atribución completa en [procedencia](../procedencia.md).
