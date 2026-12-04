# Diálogos, popovers y foco

Un diálogo que bloquea la tarea se abre con `showModal()`, no añadiendo `open` ni con `show()`. El modo modal aporta top layer, fondo inerte y gestión nativa del foco. No duplicar esos mecanismos con trampas de foco y roles que entren en conflicto. Darle nombre con `aria-labelledby` y un botón de cierre nativo.

En una confirmación destructiva, el foco inicial debe caer en la acción segura. Leer `returnValue` al cerrar y restablecerlo después; no asumir que Esc representa la confirmación ni que elimina un valor anterior.

Un menú o tooltip no necesita convertirse en diálogo modal. Para overlays no bloqueantes, considerar `popover` con semántica apropiada; no asignar `role=menu` si no se implementa su interacción de teclado. Popover no convierte por sí solo cualquier contenido en un widget accesible.

`closedby` y los comandos declarativos son mejoras opcionales: comprobar la capacidad antes de depender de ellos. Para cambios sin guardar, el flujo de cancelación y la confirmación explícita deben funcionar incluso sin `closedby`. Si se implementa cierre por clic exterior, verificar que tanto presión como liberación ocurran fuera del rectángulo del diálogo; `event.target === dialog` también puede representar su padding.

En React/Vue, abrir mediante una referencia estable en la fase cliente. Evitar `display:block` incondicional sobre `dialog`, porque puede mostrarlo cuando está cerrado. Probar Tab, Shift+Tab, Esc, foco al volver, zoom y controles no ocultos; resolver el scroll del fondo según los navegadores objetivo sin desmontar el componente nativo.

## Procedencia

Adaptación resumida al español con cambios editoriales y de seguridad. Fuentes fijadas:

- [dialog.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/ui-components/dialog.md)
- [declarative-dialog-popover-control.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/ui-behaviors/declarative-dialog-popover-control.md)

Contenido adaptado bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Atribución completa en [procedencia](../procedencia.md).
