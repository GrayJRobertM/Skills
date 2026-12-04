# Animación y top layer

La función de un diálogo o popover no debe depender de una animación. `@starting-style` define el estado de entrada; no es el estado de salida. Colocarlo después del estado abierto, con una especificidad que permita que participe en la cascada.

Si se anima un elemento que sale de top layer, considerar `display` y `overlay` además de opacidad/transformación para mantenerlo durante la transición. Declarar `transition-behavior: allow-discrete` separado y después del shorthand para evitar que este lo restablezca o que un navegador descarte toda la transición.

`CSS.supports()` puede reconocer sintaxis sin que todos los detalles se comporten igual. No retrasar la liberación de foco, la navegación o un borrado esperando un evento `transitionend` que quizá nunca ocurra; gestionar cancelación y tiempo máximo si hay trabajo ligado a ese evento.

Respetar `prefers-reduced-motion`, quitando transformaciones y reduciendo o eliminando transiciones según la interacción. No introducir parallax, movimiento continuo o animaciones que el usuario no pidió. Comprobar apertura/cierre repetidos y estado final con animación desactivada.

Mantener una alternativa sin efecto visual. La falta de `overlay` animable no justifica reemplazar un diálogo nativo por un overlay manual.

## Procedencia

Adaptación resumida al español con cambios editoriales y de seguridad. Fuentes fijadas:

- [animate-to-from-top-layer.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/ui-behaviors/animate-to-from-top-layer.md)

Contenido adaptado bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Atribución completa en [procedencia](../procedencia.md).
