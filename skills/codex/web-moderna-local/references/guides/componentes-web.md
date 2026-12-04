# Componentes web y Shadow DOM

Usar controles semánticos en la plantilla antes de recrear comportamiento con ARIA. Decidir si el control accesible es el host o un elemento interno: duplicar rol, estado y foco en ambos puede producir anuncios contradictorios.

Si el host lleva el rol/estado mediante `ElementInternals`, darle foco solo si es interactivo. Añadir tabIndex en la conexión cuando proceda, respetando un valor establecido por el consumidor; no modificar atributos del host en el constructor de un custom element. Si el control real está dentro, evaluar `delegatesFocus` con esa arquitectura en lugar de mantener dos puntos de foco.

Los IDs en `aria-labelledby` y `aria-describedby` no atraviesan Shadow Roots de forma general. Mantener etiqueta y control en el mismo árbol o usar un nombre explícito. Las propiedades de referencias a elementos tienen reglas de alcance y soporte propias; no asumir que pueden apuntar hacia cualquier árbol descendiente.

En renderizado del servidor, no evaluar `HTMLElement`, `customElements` o `attachInternals` fuera del cliente. Registrar componentes sin duplicación y limpiar listeners/observadores al desmontar según el framework.

Probar foco, nombre y estado en el árbol de accesibilidad real, no solo inspeccionando atributos. La presencia de ARIA no prueba accesibilidad.

## Procedencia

Adaptación resumida al español con cambios editoriales y de seguridad. Fuentes fijadas:

- [accessible-web-components.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/html/accessible-web-components.md)
- [web-components.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/html/web-components.md)

Contenido adaptado bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Atribución completa en [procedencia](../procedencia.md).
