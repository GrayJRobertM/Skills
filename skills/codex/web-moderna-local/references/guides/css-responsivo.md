# CSS adaptable al contenedor

Para una tarjeta reutilizable, medir el contenedor y no inferir su ancho por la ventana. Declarar `container-type: inline-size` en un ancestro; la consulta de tamaño afecta a sus descendientes, no adapta el contenedor a partir de su propio contenido.

```css
.card-slot { container-type: inline-size; }
.card { display: grid; gap: 1rem; }
@container (min-width: 32rem) {
  .card { grid-template-columns: minmax(0, 1fr) 2fr; }
}
```

El diseño base en una columna sigue funcionando si la consulta no se soporta. Usar contención `size` solo con dimensiones definidas: puede eliminar contribuciones de tamaño que el layout esperaba. Nombrar contenedores cuando hay varios anidados para no consultar el ancestro equivocado.

En Grid/Flex, revisar el mínimo intrínseco (`min-width:0`, `minmax(0,1fr)`) antes de ocultar overflow que recorta contenido. Probar textos largos, localización, zoom y ancho estrecho. Mantener el orden de lectura/teclado cuando cambia el orden visual.

No añadir una biblioteca de layout para resolver un patrón nativo si el stack y el soporte ya lo permiten. Conservar tokens, breakpoints y estilos de marca del proyecto. La detección de soporte sintáctico no sustituye una prueba del resultado renderizado.

## Procedencia

Adaptación resumida al español con cambios editoriales y de seguridad. Fuentes fijadas:

- [size-aware-styling.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/css/size-aware-styling.md)
- [responsive-design.md](https://github.com/GoogleChrome/modern-web-guidance/blob/64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65/skills/modern-web-guidance/guides/css/responsive-design.md)

Contenido adaptado bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Atribución completa en [procedencia](../procedencia.md).
