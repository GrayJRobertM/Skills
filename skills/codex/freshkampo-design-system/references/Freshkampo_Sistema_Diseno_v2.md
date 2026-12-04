# Freshkampo — Sistema de Diseño
## Guía Maestra y Especificación Técnica

| | |
|---|---|
| **Versión** | 2.1 |
| **Propietario** | TI |
| **Vigencia** | Inmediata |
| **Alcance** | Freshkampo — Web Responsive, React, React Native (Expo), Angular, Next.js |
| **Marca** | Base + sub-marcas por fruta |
| **Temas disponibles** | Zarzamora, Arándano, Frambuesa, Fresa, Higo, Espárrago, Aguacate |

---

> ## ANTES DE USAR ESTE SISTEMA
>
> Los tokens de color de cada sub-marca **no están en este archivo**. Están en archivos separados para mantener el contexto limpio.
>
> **Paso obligatorio — identifica el tema del proyecto y carga su archivo:**
>
> | Tema | Archivo a cargar |
> |---|---|
> | Zarzamora | `@DS_Tema_Zarzamora.md` |
> | Arándano | `@DS_Tema_Arandano.md` |
> | Frambuesa | `@DS_Tema_Frambuesa.md` |
> | Fresa | `@DS_Tema_Fresa.md` |
> | Higo | `@DS_Tema_Higo.md` |
> | Espárrago | `@DS_Tema_Esparrago.md` |
> | Aguacate | `@DS_Tema_Aguacate.md` |
>
> **Si no sabes qué tema aplica al proyecto actual, pregunta antes de proponer cualquier color, componente o implementación.**

---

## Índice

> **¿Primera vez aquí?** → Lee primero la [Guía de entrada rápida por rol](#guía-de-entrada-rápida-por-rol) — te lleva directo a las secciones que necesitas según si eres diseñador, dev web, dev mobile, tech lead o nuevo en el proyecto.

1. [Propósito y alcance](#1-propósito-y-alcance)
2. [Principios del sistema](#2-principios-del-sistema)
3. [Arquitectura del sistema](#3-arquitectura-del-sistema)
4. [Tokens globales obligatorios](#4-tokens-globales-obligatorios)
5. [Tipografía oficial](#5-tipografía-oficial)
6. [Espaciado, forma y elevación](#6-espaciado-forma-y-elevación)
7. [Movimiento y animación](#7-movimiento-y-animación)
8. [Catálogo de componentes y patrones](#8-catálogo-de-componentes)
   - 8.1 Tabla resumen (36 componentes)
   - 8.2 Reglas de formularios · 8.3 Reglas de dashboards
   - 8.4 Button · 8.5 Input · 8.5b Number Input · 8.5c Tag Input
   - 8.6 Select · 8.6b Combobox / Autocomplete
   - 8.7 Checkbox y Radio · 8.8 Toggle · 8.9 Tabs · 8.10 Card
   - 8.11 Badge · 8.12 Chip / Tag · 8.13 Alert · 8.13b Banner de sistema
   - 8.14 Modal · 8.15 Toast · 8.16 Dropdown · 8.17 Tooltip · 8.18 Avatar
   - 8.19 Breadcrumbs · 8.20 Pagination · 8.21 Progress bar
   - 8.22 Skeleton loader · 8.22b Spinner · 8.22c Accordion
   - 8.23 Stepper · 8.24 Empty state · 8.25 File upload
   - 8.26 Topbar · 8.26b Table *(spec unificada)* · 8.26c Divider · 8.26d Date picker
   - 8.27 Side nav · 8.28 Bottom sheet · 8.28b List / List item
   - 8.29 Patrones de navegación
   - 8.30 Patrones de estado de pantalla
   - 8.31 Patrones de datos y visualización · 8.31.6 Timeline
   - 8.32 Iconografía (Heroicons v2, escala, colores, accesibilidad, implementación por stack)
9. [Catálogo de sub-marcas por fruta](#9-catálogo-de-sub-marcas-por-fruta)
10. [Layout y responsive](#10-layout-y-responsive)
11. [Accesibilidad mínima obligatoria](#11-accesibilidad-mínima-obligatoria)
12. [Gobernanza y excepciones](#12-gobernanza-y-excepciones)
    - 12.1 Versionado semántico
    - 12.2 Proceso RFC para nuevos componentes
    - 12.3 Formato de changelog
    - 12.4 Proceso para nuevos temas
    - 12.5 Manejo de excepciones visuales
    - 12.6 Estructura de carpetas por stack
    - 12.7 Tokens ejecutables (`@freshkampo/tokens`)
13. [Anexos técnicos](#13-anexos-técnicos)
14. [Casos de uso recomendados](#14-casos-de-uso-recomendados)
15. [Checklist de revisión UI](#15-checklist-de-revisión-ui)
16. [Decisión final](#16-decisión-final)

---

## Guía de entrada rápida por rol

El documento completo tiene más de 6000 líneas. Usa esta guía para ir directo a lo que necesitas según tu rol.

---

### Soy diseñador UI/UX

**Objetivo:** entender las reglas visuales, los tokens disponibles y cómo especificar componentes sin romper el sistema.

| Prioridad | Qué leer | Por qué |
|---|---|---|
| 1 | §2 Principios | Las 7 reglas que guían toda decisión de diseño |
| 2 | §4 Tokens globales | Colores, tipografía, spacing, radios, sombras disponibles |
| 3 | §5 Tipografía | Escala de roles y cuándo usar cada uno |
| 4 | §8.1 Tabla resumen | Los 36 componentes de un vistazo |
| 5 | §8.4–§8.32 | Spec de cada componente (anatomía, variantes, do/don't) |
| 6 | §9 Sub-marcas | Los 7 temas de fruta y sus personalidades |
| 7 | §11 Accesibilidad | Reglas de contraste y estados obligatorios |
| 8 | §15 Checklist | Revisión antes de entregar un diseño |

**Lo que NO necesitas leer:** §13 Anexos técnicos (snippets de código), §12.7 Tokens ejecutables.

---

### Soy desarrollador web (React / Next.js)

**Objetivo:** implementar componentes correctamente, conectar el sistema de tokens y mantener consistencia entre vistas.

| Prioridad | Qué leer | Por qué |
|---|---|---|
| 1 | §3 Arquitectura | Cómo funcionan los dos layers: base + tema |
| 2 | §13.2 CSS custom properties | El bloque `:root` que debes copiar al proyecto |
| 3 | §13.5 Next.js | `ThemeScript`, `useTheme`, `tailwind.config.ts` |
| 4 | §12.6 Estructura de carpetas | Dónde poner qué archivo |
| 5 | §8.4–§8.32 | Specs y snippets React de cada componente |
| 6 | §10 Layout | Breakpoints, grid, patrones de layout |
| 7 | §11 Accesibilidad | Focus, ARIA, touch targets |
| 8 | §15 Checklist | Revisión antes de hacer PR |

**Inicio rápido:** copia `tokens.css` de §13.2 → copia `tailwind.config.ts` de §13.5 → implementa `ThemeScript` → ya puedes usar cualquier componente con tokens.

---

### Soy desarrollador web (Angular)

**Objetivo:** integrar el sistema en un proyecto Angular con Tailwind CSS y Angular Material.

| Prioridad | Qué leer | Por qué |
|---|---|---|
| 1 | §3 Arquitectura | Modelo base + tema |
| 2 | §13.2 CSS custom properties | Bloque `:root` para tu `styles.scss` |
| 3 | §13.4 Angular completo | `ThemeService`, `ThemeDirective`, `tailwind.config.ts`, `_material-overrides.scss` |
| 4 | §12.6 Estructura de carpetas | Convención para Angular |
| 5 | §8.4–§8.32 | Specs de componentes (los snippets HTML son de Angular) |
| 6 | §8.32 Iconografía | Instalación de `@ng-icons/heroicons` y reglas de uso |
| 7 | §15 Checklist | Revisión antes de merge |

**Inicio rápido:** `ThemeService` en §13.4 → `styles.scss` con `@import 'styles/tokens-freshkampo'` → `tailwind.config.ts` de §13.4 → componentes listos.

---

### Soy desarrollador mobile (React Native / Expo)

**Objetivo:** aplicar el sistema de diseño en una app Expo con soporte de temas y dark mode.

| Prioridad | Qué leer | Por qué |
|---|---|---|
| 1 | §3 Arquitectura | Los dos layers y cómo se activa un tema |
| 2 | §13.3 React Native completo | `tokens.ts`, `themes.ts`, `ThemeContext.tsx`, `useLayout.ts` |
| 3 | §8.29 Patrones de navegación | Bottom Tab Bar, Stack, Drawer — cuándo usar cada uno |
| 4 | §10.6 Responsive RN | SafeArea, FlatList, useWindowDimensions |
| 5 | §8.4–§8.32 | Specs de componentes (hay snippets RN en los más usados) |
| 6 | §8.32 Iconografía | `react-native-heroicons` y wrapper `Icon` |
| 7 | §11 Accesibilidad | `accessibilityRole`, `accessibilityLabel`, `AccessibilityInfo` |

**Inicio rápido:** copia `src/theme/` completo de §13.3 → envuelve `App.tsx` con `<ThemeProvider>` → usa `useTheme()` en cada componente → tokens disponibles.

> **Nota importante:** en React Native los valores de spacing, radios y controles son **números sin unidad** (dp), no `px`. `base.control.md = 44`, no `44px`. Ver comentario al inicio de `tokens.ts` en §13.3.

---

### Soy tech lead / revisor de PR

**Objetivo:** verificar que una implementación respeta el sistema sin tener que leer todo el documento.

| Prioridad | Qué leer | Por qué |
|---|---|---|
| 1 | §2 Principios | Las 7 reglas que cualquier PR debe respetar |
| 2 | §11.1 Anti-patterns de contraste | Los 6 patrones prohibidos más comunes |
| 3 | §12.5 Manejo de excepciones | Cómo debe verse un `DS-EXCEPTION` válido |
| 4 | §15 Checklist de revisión | 34 ítems para auditar una vista completa |
| 5 | §12.2 RFC | Cuándo una nueva UI requiere aprobación formal |

**Señales de alerta en un PR:** valores hex directos en estilos, `#FFFFFF` hardcodeado sobre botones primary, componentes de 36px o menos en mobile, `transition: all`, `role="banner"` en divs.

---

### Soy nuevo en el proyecto (cualquier rol)

Lee en este orden en tu primer día:

1. **§2 Principios** (5 min) — las 7 reglas que gobiernan todo
2. **§9 Catálogo de sub-marcas** (3 min) — identifica el tema de tu proyecto
3. **§8.1 Tabla resumen** (5 min) — los 36 componentes disponibles
4. **Tu sección de stack** (§13.2 / §13.3 / §13.4 / §13.5) — setup técnico
5. **§15 Checklist** (3 min) — lo que revisarán en tu primer PR

Tiempo total estimado para estar operativo: **45–60 minutos**.

---

## 1. Propósito y alcance

Este documento define el sistema de diseño oficial de Freshkampo para productos internos en web responsive, React, React Native (Expo), Angular y Next.js. Su objetivo es alinear experiencia, apariencia visual y criterios de implementación para que cualquier nuevo proyecto pueda adoptar una marca base consistente y una sub-marca por fruta sin reinterpretar decisiones de UI.

- Uso exclusivo para aplicaciones internas de Freshkampo.
- Arquitectura visual: marca base compartida + sub-marcas por fruta.
- Una app o proyecto usa exactamente un solo tema activo.
- La consistencia visual tiene prioridad sobre la adaptación nativa.
- El documento incluye reglas de UX, tokens, componentes, dark mode, accesibilidad, gobernanza y anexos técnicos.

> **Regla operativa:** un equipo puede pedir "aplicar tema Fresa" o "aplicar tema Aguacate" y la implementación debe mapear automáticamente el proyecto al set completo de tokens temáticos, sin modificar la base compartida.

---

## 2. Principios del sistema

1. **Consistencia primero.** Toda pantalla debe sentirse parte del mismo ecosistema Freshkampo, independientemente del stack.
2. **Base compartida, branding controlado.** Los neutrales, spacing, radios, alturas, estados y estructura de componentes no cambian por tema.
3. **Tema único por producto.** La fruta seleccionada cambia identidad y personalidad UX, no la arquitectura del sistema.
4. **Claridad operacional.** Formularios y dashboards son los patrones prioritarios del sistema.
5. **Accesibilidad pragmática.** Se corrigen contrastes y estados para mejorar legibilidad y touch targets, sin alejarse visualmente del adjunto.
6. **Tokens siempre, valores hardcodeados nunca.** Ninguna implementación puede usar valores de color, espacio o radio directamente — siempre deben referenciarse como tokens.
7. **Diseñar para el estado más difícil primero.** Todo componente debe tener definidos sus estados de error, vacío y carga antes de darse por completo.

---

## 3. Arquitectura del sistema

El sistema se compone de dos capas obligatorias:

1. **Capa base global.** Define neutrales, superficies, tipografía, spacing, radios, elevación, alturas, estados y reglas de interacción.
2. **Capa temática por fruta.** Define primary, hover, active, soft, secondary, accent y variaciones dark del proyecto.

### 3.1 Convención de nombrado

Se adopta una convención híbrida en inglés, semántica y orientada a implementación:

```
color.background.default
color.surface.default
color.surface.carton
color.surface.elevated
color.text.primary
color.text.secondary
color.text.disabled
color.text.inverse
color.status.success
color.status.warning
color.status.error
color.status.info
color.border.subtle
color.border.default
color.border.focus
color.surface.overlay
theme.primary
theme.primary.hover
theme.primary.active
theme.primary.soft
theme.primary.glow
theme.secondary
theme.accent
theme.onPrimary
theme.onAccent
theme.surfaceTint
theme.borderTint
size.control.md
radius.md
space.4
shadow.sm
motion.duration.normal
motion.easing.standard
z.modal
```

### 3.2 Convención de props en componentes

Los props de componentes siguen esta nomenclatura consistente en todos los stacks:

| Prop | Controla | Valores típicos | Ejemplo |
|---|---|---|---|
| `variant` | Aspecto visual / semántica | `primary`, `secondary`, `ghost`, `destructive` | `<Button variant="ghost">` |
| `size` | Dimensión / densidad | `sm`, `md`, `lg`, `compact`, `regular`, `comfortable` | `<Input size="sm">` |
| `mode` | Comportamiento / fuente de datos | `local`, `async`, `single`, `multi` | `<Combobox mode="async">` |
| `type` | Semántica HTML nativa | `button`, `submit`, `reset` | `<button type="submit">` |

**Regla:** nunca usar `type` para aspecto visual ni `variant` para semántica HTML.

### 3.3 Regla de activación del tema

```json
theme.name = "arandano"
theme.name = "fresa"
theme.name = "aguacate"
```

La fruta no puede mezclarse con otra en un mismo producto. La combinación de temas está prohibida en v2.

---

## 4. Tokens globales obligatorios

Estos tokens nunca cambian entre proyectos y deben definirse de manera idéntica en todos los stacks.

### 4.1 Colores de superficie y fondo

| Token | Valor light | Valor dark | Uso |
|---|---|---|---|
| `background.default` | `#F9FAFA` | `#111827` | Fondo principal de la app |
| `background.subtle` | `#F3F4F6` | `#0D1117` | Fondo ligeramente hundido — inputs disabled, áreas de código, secciones de bajo énfasis |
| `surface.default` | `#FFFFFF` | `#18212F` | Tarjetas, modales, paneles |
| `surface.elevated` | `#FFFFFF` | `#1F2937` | Superficies flotantes (dropdowns, tooltips) |
| `surface.carton` | `#D4BC9D` | `#3D2F1F` | Superficie cálida de soporte / acento agro — usar en: fondos de cards de producto agro, icon boxes de categorías de campo, accent decorativo en dashboards de trazabilidad. No usar como fondo de texto de cuerpo — verificar contraste antes de cada uso. |
| `surface.overlay` | `rgba(0,0,0,0.40)` | `rgba(0,0,0,0.60)` | Backdrop de modales y drawers |

### 4.2 Colores de texto

| Token | Valor light | Valor dark | Uso |
|---|---|---|---|
| `text.primary` | `#1F2937` | `#F8FAFC` | Texto principal, títulos |
| `text.secondary` | `#4B5563` | `#CBD5E1` | Texto de soporte, descripción |
| `text.disabled` | `#9CA3AF` | `#4B5563` | Texto en estados deshabilitados |
| `text.inverse` | `#FFFFFF` | `#1F2937` | Texto sobre fondos oscuros / primarios |
| `text.onPrimary` *(alias)* | — | — | **No es un token base.** Es un alias conceptual de `theme.onPrimary`. En código usar siempre `var(--fk-theme-on-primary)`. Cada tema define su valor propio. |

> **v2.1 — `text.secondary` actualizado de `#6B7280` a `#4B5563`:** el valor anterior daba 4.43:1 sobre `surface.default` y fallaba en superficies con tinte temático (`surface-tint`). El nuevo valor (#4B5563) alcanza **7.56:1** sobre blanco puro, **6.87:1** sobre `background.subtle` (#F3F4F6) y **7.23:1** sobre `background.default` (#F9FAFA) — cumple WCAG AA en todos los fondos del sistema.

> **Nota `text.onPrimary` en dark mode:** Este token base define `#FFFFFF` como valor de referencia, pero en dark mode cada tema expone su propio `theme.onPrimary` ya que los primaries pasteles del dark mode requieren texto oscuro (`#111827`) para cumplir WCAG AA. Las implementaciones **deben** usar `var(--fk-theme-on-primary)` / `theme.onPrimary` del tema activo, nunca este token base directamente ni `#FFFFFF` hardcodeado. Los 7 temas definen este valor en §13.2 (CSS) y §13.3 (React Native).

### 4.3 Colores de borde

| Token | Valor light | Valor dark | Uso |
|---|---|---|---|
| `border.subtle` | `#E5E7EB` | `#334155` | Bordes suaves, separadores |
| `border.default` | `#D0D5DD` | `#475569` | Bordes estándar de componentes |
| `border.strong` | `#9CA3AF` | `#64748B` | Bordes de alto énfasis — separadores prominentes, bordes de tabla con datos críticos |
| `border.focus` | usa `theme.primary` | usa `theme.primary` | Focus ring visible en elementos interactivos |

> **Regla:** `border.focus` siempre toma el valor de `theme.primary` del tema activo. Nunca se hardcodea un color de foco.
>
> **Fallback obligatorio:** definir `--fk-global-border-focus` con un valor de respaldo por si el tema no carga (ej: SSR, JS desactivado). Usar el primario del tema por defecto del proyecto: `--fk-global-border-focus: var(--fk-theme-primary, #296199);`. Sin este fallback el focus ring puede quedar invisible — fallo de accesibilidad crítico.

### 4.4 Colores de estado

| Token | Valor light | Valor dark | Uso |
|---|---|---|---|
| `status.success` | `#3D9A00` | `#4ABA00` | Éxito, confirmación, validación positiva |
| `status.success.soft` | `#F0F9E8` | `#1A2E12` | Fondo suave de alertas de éxito |
| `status.warning` | `#D97706` | `#F59E0B` | Advertencias, estados pendientes, precaución |
| `status.warning.soft` | `#FFFBEB` | `#2D2007` | Fondo suave de alertas de advertencia |
| `status.error` | `#CA4030` | `#F26450` | Errores, validación negativa, destrucción |
| `status.error.soft` | `#FFF1EF` | `#2E100C` | Fondo suave de alertas de error |
| `status.info` | `#296199` | `#5B9ECF` | Información neutral, onboarding, ayuda |
| `status.info.soft` | `#EEF4F8` | `#0F2133` | Fondo suave de alertas informativas |

> **Nota sobre `status.success`:** El verde fue ajustado de `#A5D642` a `#3D9A00` para cumplir contraste WCAG AA (4.5:1) sobre superficies blancas en texto. El verde lima original puede usarse como acento visual no funcional.

> **Nota sobre valores dark de `status.*`:** Los colores sólidos dark mode son versiones más claras/saturadas para mantener contraste ≥ 4.5:1 sobre `surface.default` dark (`#18212F`). Los valores `.soft` dark son fondos muy oscuros que mantienen el matiz cromático sin saturar la interfaz. Verificar contraste al usar texto `status.*` sobre `.soft` en dark mode — usar `text.primary` dark como alternativa si el ratio cae por debajo de 4.5:1.

### 4.5 Escala de z-index

| Token | Valor | Uso |
|---|---|---|
| `z.base` | `0` | Elementos en flujo normal |
| `z.raised` | `10` | Cards con hover, elementos interactivos elevados |
| `z.dropdown` | `100` | Dropdowns, selects, menús contextuales |
| `z.sticky` | `200` | Headers sticky, sidebars fijas |
| `z.overlay` | `300` | Backdrops de modal y drawer |
| `z.modal` | `400` | Modales, dialogs |
| `z.toast` | `500` | Toasts y snackbars (siempre sobre modales) |
| `z.tooltip` | `600` | Tooltips (siempre en el nivel más alto) |

### 4.6 Escala de radios

| Token | Valor | Uso |
|---|---|---|
| `radius.xs` | `4px` | Badges pequeños, chips compactos |
| `radius.sm` | `8px` | Inputs, selects, botones compactos |
| `radius.md` | `12px` | Botones estándar, elementos base |
| `radius.lg` | `16px` | Cards, paneles, modales |
| `radius.xl` | `20px` | Cards premium, bottom sheets |
| `radius.full` | `9999px` | Pills, avatares circulares, toggles — equivale a `50%` pero como valor fijo funciona correctamente con `box-shadow` y `outline-offset` en todos los browsers |

### 4.7 Escala de espaciado

Basada en múltiplos de 4px.

| Token | Valor | Uso frecuente |
|---|---|---|
| `space.1` | `4px` | Gap interno mínimo, separación de iconos |
| `space.2` | `8px` | Padding compacto, gap entre elementos inline |
| `space.3` | `12px` | Padding de badges, gaps en listas densas |
| `space.4` | `16px` | Padding estándar de componente, gap de sección |
| `space.5` | `20px` | Padding cómodo en mobile |
| `space.6` | `24px` | Separación entre grupos de elementos |
| `space.8` | `32px` | Separación de secciones mayores |
| `space.10` | `40px` | Espaciado generoso entre bloques |
| `space.12` | `48px` | Espaciado de sección en desktop |
| `space.16` | `64px` | Márgenes de página en desktop |
| `space.20` | `80px` | Secciones de hero o landing |

### 4.8 Alturas de control

| Token | Valor | Uso |
|---|---|---|
| `control.sm` | `36px` | Controles secundarios, filtros compactos |
| `control.md` | `44px` | Altura estándar — mínimo táctil WCAG |
| `control.lg` | `52px` | CTA principal, botones prominentes |

### 4.9 Dark mode — resumen de capa base

El dark mode reutiliza la misma jerarquía semántica de tokens. Solo cambian los valores mapeados. Ver columna "Valor dark" en cada tabla de esta sección.

> **Regla:** Nunca crear un token exclusivo de dark mode. Todos los tokens deben funcionar en ambos modos; el sistema de temas aplica el valor correcto según el contexto.

---

## 5. Tipografía oficial

### 5.1 Familias tipográficas

| Plataforma | Fuente primaria | Fuente monoespaciada | Fallback sans |
|---|---|---|---|
| Web responsive / React / Angular / Next.js | Inter | JetBrains Mono | `system-ui, Segoe UI, sans-serif` |
| React Native (Expo) | Inter via `expo-font` | JetBrains Mono via `expo-font` | `System` del dispositivo |
| Android nativo (referencia) | Roboto | Roboto Mono | `sans-serif` |
| iOS nativo (referencia) | SF Pro | SF Mono | `system` |

**Token de familia monoespaciada:** `font.mono` = `'JetBrains Mono', 'Roboto Mono', 'SF Mono', monospace`

> **Cuándo usar la fuente monoespaciada:** IDs de lote, códigos de trazabilidad, identificadores de finca, hashes, valores de API, fragmentos de código en documentación interna. Nunca para texto de interfaz general.

### 5.2 Escala tipográfica

| Rol | Tamaño | Peso | Line height | Letter spacing | Uso |
|---|---|---|---|---|---|
| `Display` | `32px` | `700` | `38px` | `-0.02em` | Pantallas clave web, splash |
| `H1` | `28px` | `700` | `34px` | `-0.01em` | Títulos de vista |
| `H2` | `24px` | `700` | `30px` | `-0.01em` | Secciones principales |
| `H3` | `20px` | `600` | `26px` | `0` | Subsecciones, títulos de card |
| `H4` | `18px` | `600` | `24px` | `0` | Grupos de formulario, títulos de tabla |
| `Body` | `16px` | `400` | `24px` | `0` | Texto base, párrafos |
| `Body strong` | `16px` | `600` | `24px` | `0` | Texto base con énfasis |
| `Body small` | `14px` | `400` | `20px` | `0` | Soporte, helper text, texto secundario |
| `Label` | `14px` | `600` | `18px` | `0.01em` | Botones, tabs, labels de input |
| `Caption` | `12px` | `500` | `16px` | `0.02em` | Badges, metadata, timestamps |
| `Overline` | `11px` | `600` | `14px` | `0.08em` | Categorías, etiquetas de sección en mayúsculas |
| `Code` | `13px` | `400` | `20px` | `0` | IDs de lote, códigos de trazabilidad, hashes, valores técnicos — usa `font.mono` |

> **Regla:** `Overline` siempre se renderiza en `text-transform: uppercase`. El resto de roles nunca usa `uppercase` automático.
> **Regla:** `Code` siempre usa la familia `font.mono`. El tamaño visual es 1px menor que `Body small` para compensar el mayor ancho óptico de las fuentes monoespaciadas.

### 5.3 Escala tipográfica en mobile

En pantallas menores a `768px`, los roles de display y encabezados se reducen para mantener legibilidad:

| Rol | Tamaño desktop | Tamaño mobile |
|---|---|---|
| `Display` | `32px` | `26px` |
| `H1` | `28px` | `22px` |
| `H2` | `24px` | `20px` |
| `H3` | `20px` | `18px` |
| `H4` | `18px` | `16px` |
| `Body` en adelante | sin cambio | sin cambio |

> `Body`, `Label` y `Caption` no se reducen en mobile. El tamaño mínimo funcional es `12px` (Caption).

### 5.4 Reglas de uso tipográfico

- Máximo 2 pesos tipográficos por pantalla (400 + 600, o 400 + 700). Mezclar los tres es permitido solo en dashboards complejos.
- No usar `text-decoration: underline` para jerarquía visual — solo para links navegables.
- Los números en tablas y KPIs usan `font-variant-numeric: tabular-nums` para alineación correcta.
- Los roles `H1`–`H4` nunca deben usarse en un componente repetido (ej: cada row de una lista). Usar `Body strong` en esos casos.

---

## 6. Espaciado, forma y elevación

### 6.1 Reglas generales

- Radio base de componente: `12px` (`radius.md`).
- Radio recomendado de card: `16px` (`radius.lg`).
- Radio premium (modales, bottom sheets): `20px` (`radius.xl`).
- Padding de página en mobile: `16px` (`space.4`).
- Padding de página en tablet: `24px` (`space.6`).
- Padding de página en desktop: `32px`–`48px` (`space.8`–`space.12`).
- Altura mínima táctil: `44px` (`control.md`). Nunca por debajo de este valor en elementos interactivos.
- No se permiten versiones compactas de componentes en mobile (solo en desktop con `control.sm`).

### 6.2 Tokens de elevación / sombra

Las sombras son sutiles y nunca agresivas. Sirven para comunicar jerarquía de capas, no para decorar.

| Token | Valor CSS | Uso |
|---|---|---|
| `shadow.none` | `none` | Estado base de elementos planos |
| `shadow.xs` | `0 1px 2px rgba(0,0,0,0.06)` | Inputs, selects en focus |
| `shadow.sm` | `0 1px 3px rgba(0,0,0,0.08), 0 1px 2px rgba(0,0,0,0.06)` | Cards estándar, botones elevados |
| `shadow.md` | `0 4px 6px rgba(0,0,0,0.07), 0 2px 4px rgba(0,0,0,0.06)` | Dropdowns, panels flotantes |
| `shadow.lg` | `0 10px 15px rgba(0,0,0,0.08), 0 4px 6px rgba(0,0,0,0.05)` | Modales, bottom sheets, sidebars |
| `shadow.xl` | `0 20px 25px rgba(0,0,0,0.10), 0 8px 10px rgba(0,0,0,0.06)` | Popovers prominentes, comandos globales |
| `shadow.inner` | `inset 0 2px 4px rgba(0,0,0,0.06)` | Inputs en estado `default` para dar profundidad, áreas de código, dropzones activas |

**En dark mode:** reducir opacidad de todas las sombras en un 30% o reemplazar por bordes `border.subtle` como separador de capa. En React Native, usar `boxShadow` (RN 0.81+) en vez de `elevation` de Android — se recorta a las esquinas redondeadas y evita el recuadro gris de `elevation` (ver referencia de implementación en §13.3).

### 6.3 Reglas de uso de sombras

- Una card en estado default: `shadow.sm`.
- Una card en hover: `shadow.md`.
- Dropdowns y menús: `shadow.md`.
- Modales: `shadow.lg`.
- Nunca usar más de un nivel de sombra en el mismo elemento.
- No combinar sombra + borde en el mismo componente (elegir uno según contexto).

---

## 7. Movimiento y animación

El movimiento en el sistema es funcional, no decorativo. Su propósito es orientar la atención y confirmar acciones, no entretener.

### 7.1 Tokens de duración

| Token | Valor | Uso |
|---|---|---|
| `motion.duration.instant` | `50ms` | Cambios de estado inmediatos (color de borde en focus) |
| `motion.duration.fast` | `100ms` | Hover sobre botones, badges, chips |
| `motion.duration.normal` | `200ms` | Transiciones de estado estándar (inputs, cards) |
| `motion.duration.slow` | `300ms` | Aparición de modales, drawers, bottom sheets |
| `motion.duration.xslow` | `400ms` | Animaciones de página completa, onboarding |

### 7.2 Tokens de easing

| Token | Valor CSS | Uso |
|---|---|---|
| `motion.easing.standard` | `cubic-bezier(0.4, 0, 0.2, 1)` | Transiciones de estado (la mayoría) |
| `motion.easing.decelerate` | `cubic-bezier(0, 0, 0.2, 1)` | Elementos que entran a la pantalla |
| `motion.easing.accelerate` | `cubic-bezier(0.4, 0, 1, 1)` | Elementos que salen de la pantalla |
| `motion.easing.spring` | `cubic-bezier(0.34, 1.56, 0.64, 1)` | Feedback táctil, confirmaciones positivas |

### 7.3 Reglas de movimiento

- **Botón:** `background-color` y `box-shadow` con `motion.duration.fast` + `motion.easing.standard`.
- **Input focus:** `border-color` y `box-shadow` con `motion.duration.instant`.
- **Modal / drawer:** entrada con `motion.duration.slow` + `motion.easing.decelerate`; salida con `motion.duration.normal` + `motion.easing.accelerate`.
- **Toast:** entrada desde abajo con `motion.duration.slow` + `motion.easing.decelerate`.
- **Dropdown:** `opacity` + `transform: translateY(-4px → 0)` con `motion.duration.normal`.
- **Skeleton loader:** pulso de `opacity` entre `0.4` y `1.0` con duración `1.4s` infinito.
- No usar `transition: all`. Siempre especificar la propiedad que transiciona.
- En React Native, usar `Animated` API o `react-native-reanimated`. Respetar `prefers-reduced-motion` en web.

### 7.4 Preferencia de movimiento reducido

```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

En React Native, consultar `AccessibilityInfo.isReduceMotionEnabled()`.

---

## 8. Catálogo de componentes

Todos los componentes deben definirse para los estados: `default`, `hover`, `focus`, `active`, `disabled`, `loading`, `error` y `success` cuando aplique.

### 8.1 Tabla resumen de componentes

| Componente | Altura base | Uso primario | Estados | Densidades |
|---|---|---|---|---|
| Botón primario | `44px / 52px` | CTA principal | default/hover/focus/active/disabled/loading | compact/regular/comfortable |
| Botón secundario | `44px / 52px` | Acción secundaria | default/hover/focus/active/disabled | compact/regular/comfortable |
| Botón ghost | `44px / 52px` | Acciones de bajo énfasis | default/hover/focus/active/disabled | compact/regular/comfortable |
| Botón destructivo | `44px / 52px` | Eliminar, cancelar permanente | default/hover/focus/active/disabled/loading | regular |
| Input text | `44px` | Formularios | default/hover/focus/disabled/error/success | compact/regular |
| Textarea | auto (min `88px`) | Texto libre | default/hover/focus/disabled/error | regular |
| Select | `44px` | Formularios | default/hover/focus/disabled/error | compact/regular |
| Checkbox | `20px` | Selección múltiple | default/hover/focus/checked/disabled | regular |
| Radio button | `20px` | Selección única | default/hover/focus/checked/disabled | regular |
| Toggle / switch | `24px` | Activar/desactivar | default/hover/focus/on/off/disabled | regular |
| Search input | `44px` | Búsqueda global o local | default/hover/focus/loading/clear | regular |
| Tabs | `44px` | Cambio de contexto | default/hover/focus/active/disabled | regular |
| Pill tabs | `34px` | Filtros inline | default/hover/focus/active/disabled | regular |
| Card | auto | Resumen y dashboard | default/hover/loading | regular |
| Badge | `20px–28px` | Estado corto, conteo | default | regular |
| Chip / Tag | `28px–32px` | Filtros activos, categorías | default/hover/removable/disabled | regular |
| Alert / inline message | auto | Feedback crítico | success/warning/error/info | compact/regular |
| Toast / Snackbar | auto | Feedback transitorio | success/warning/error/info | compact/regular |
| Tooltip | auto | Ayuda contextual | default | regular |
| Modal / Dialog | auto | Confirmación / detalle | default/loading | regular |
| Bottom sheet | auto | Acciones en mobile | default/loading | regular |
| Dropdown / Menu | auto | Acciones contextuales | default/hover/focus/disabled | regular |
| Avatar | `32px–48px` | Identidad de usuario | default/loading | sm/md/lg |
| Table | auto | Dashboard y consulta | default/hover/loading/empty/error | compact/regular/comfortable |
| Pagination | `44px` | Navegación de tabla | default/hover/focus/disabled/active | regular |
| Progress bar | `4px–8px` | Progreso determinado | default/indeterminate/complete | regular |
| Skeleton loader | auto | Estado de carga | animating | regular |
| Topbar / App bar | `56px` | Navegación superior | default | regular |
| Side nav | auto | Navegación desktop | default/hover/active/collapsed | regular |
| Breadcrumbs | auto | Navegación jerárquica | default/hover | regular |
| Divider | `1px` | Separación visual | horizontal/vertical | regular |
| Empty state | auto | Sin datos / primer uso | default | regular |
| Stepper | `32px` | Formularios multi-paso | default/active/complete/error | regular |
| File upload | `44px` o área | Carga de archivos | default/hover/dragover/loading/error | regular |
| Date picker | auto | Selección de fecha | default/focus/disabled/error | regular |
| Number Input *(§8.5b)* | `44px` | Valores numéricos con step | default/focus/error/disabled | compact/regular/comfortable |
| Tag Input *(§8.5c)* | `44px` min | Múltiples valores libres | default/focus/error/disabled | regular |
| Combobox / Autocomplete *(§8.6b)* | `44px` | Select con búsqueda | default/hover/focus/loading/disabled/error | regular |
| Banner de sistema *(§8.13b)* | auto | Estado global de la app | info/warning/error/success/primary | compact/regular |
| Spinner *(§8.22b)* | variable | Indicador de carga | animating | xs/sm/md/lg/xl |
| Accordion *(§8.22c)* | `44px` trigger | Contenido colapsable | default/hover/open/disabled | compact/regular |
| List / List item *(§8.28b)* | `44px` | Colecciones de ítems | default/hover/selected/disabled | compact/regular/comfortable |
| Timeline *(§8.31.6)* | auto | Secuencias de eventos | vertical/horizontal | regular |
| PhoneInput *(§8.5d)* | `52px` | Teléfono con selector de código de país | default/focus/error/disabled | regular |

### 8.2 Reglas específicas para formularios

- Form label siempre visible; no depender exclusivamente de placeholder.
- Placeholder debe aclarar el formato esperado (ej: "DD/MM/AAAA"), no repetir el label.
- Helper text y error text siempre debajo del control, alineado a la izquierda.
- Focus ring: `2px solid border.focus` con `outline-offset: 2px`.
- Campos con error usan borde + ícono + texto de error; nunca solo color del borde.
- La acción principal del formulario debe conservar la posición más prominente del flujo.
- Grupos de campos relacionados se separan con `space.6` entre sí.
- Formularios de más de 5 campos deben considerar el patrón de `Stepper`.

### 8.3 Reglas específicas para dashboards

- La jerarquía nace de tarjetas, spacing y tipografía antes que del color.
- Una vista no debe usar más de un color temático dominante por pantalla.
- Los KPIs críticos pueden usar el tema; métricas neutras permanecen sobre la capa base.
- Tablas y filtros deben sentirse utilitarios, no promocionales.
- Los valores numéricos en KPIs usan el rol tipográfico `H1` o `H2` + `font-variant-numeric: tabular-nums`.
- Cada card de KPI debe comunicar: valor, etiqueta y, opcionalmente, variación (delta).

---

## 8.4 Button — especificación

### Anatomía
```
[ icon? ][ label ][ loading spinner? ]
```
El ícono siempre va a la izquierda del label. El spinner reemplaza al ícono en estado loading y el texto del label se mantiene visible para preservar el ancho del botón.

### Variantes y specs

| Variante | Fondo | Texto | Borde | Uso |
|---|---|---|---|---|
| **Primary** | `theme.primary` | `theme.onPrimary` | ninguno | CTA principal de la vista |
| **Secondary** | `surface.default` | `theme.primary` | `1px theme.primary` | Acción secundaria |
| **Ghost** | transparente | `theme.primary` | ninguno | Acciones de bajo énfasis |
| **Destructive** | `status.error` | `#FFFFFF` | ninguno | Eliminar, acción permanente |
| **Ghost destructive** | transparente | `status.error` | ninguno | Cancelar permanente inline |

### Tamaños

| Size | Altura | Padding H | Tipo de uso |
|---|---|---|---|
| `sm` | `control.sm` — 36px | `space.3` — 12px | Acciones compactas, **solo en desktop**. Prohibido en mobile (touch target < 44px). |
| `md` | `control.md` — 44px | `space.5` — 20px | Estándar en todas las plataformas |
| `lg` | `control.lg` — 52px | `space.6` — 24px | CTA principal prominente |

### Estados

| Estado | Cambio visual |
|---|---|
| `hover` | `background → theme.primary.hover` (Primary); `opacity: 0.08` overlay (Ghost) |
| `focus` | `outline: 2px solid border.focus; outline-offset: 2px` |
| `active` | `background → theme.primary.active`; `transform: scale(0.98)` |
| `disabled` | `opacity: 0.4`; `cursor: not-allowed`; no hover |
| `loading` | Spinner en lugar de ícono; texto visible; `pointer-events: none` |

### Reglas do / don't
- **Do:** usar Primary para una sola acción por vista.
- **Do:** agrupar Ghost + Secondary cuando hay dos acciones complementarias (cancelar / confirmar).
- **Don't:** usar más de un botón Primary en la misma sección visible.
- **Don't:** truncar el label del botón — ajustar el texto o el ancho del contenedor.

### Snippet React

```tsx
interface ButtonProps {
  variant?: 'primary' | 'secondary' | 'ghost' | 'destructive';
  size?: 'sm' | 'md' | 'lg';
  loading?: boolean;
  disabled?: boolean;
  icon?: React.ReactNode;
  children: React.ReactNode;
  onClick?: () => void;
}

// Requiere tailwind.config.ts con los tokens mapeados (ver §13.4 y §13.5).
// Si están mapeados: usar clases semánticas ('h-control-md', 'text-label').
// Si no están mapeados: usar var() como fallback (forma mostrada abajo).
const sizeStyles = {
  sm: 'h-[var(--fk-control-sm)] px-[var(--fk-space-3)] text-[13px]', // 13px = Caption / Label compacto
  md: 'h-[var(--fk-control-md)] px-[var(--fk-space-5)] text-[14px]', // 14px = Label
  lg: 'h-[var(--fk-control-lg)] px-[var(--fk-space-6)] text-[15px]', // 15px = Label cómodo
};

// Con tailwind.config.ts del proyecto configurado (ver §13.4 Angular / §13.5 Next.js):
// usar clases semánticas nombradas: bg-theme-primary, text-theme-on-primary, etc.
// Sin mapeo Tailwind, usar var() como fallback (mostrado abajo).
const variantStyles = {
  primary:    'bg-[var(--fk-theme-primary)] text-[var(--fk-theme-on-primary)] hover:bg-[var(--fk-theme-primary-hover)]',
  secondary:  'bg-[var(--fk-global-surface-default)] text-[var(--fk-theme-primary)] border border-[var(--fk-theme-primary)] hover:bg-[var(--fk-theme-primary-soft)]',
  ghost:      'bg-transparent text-[var(--fk-theme-primary)] hover:bg-[var(--fk-theme-primary-soft)]',
  destructive:'bg-[var(--fk-global-status-error)] text-[var(--fk-global-text-inverse)] hover:opacity-90',
};
```

---

## 8.5 Input — especificación

### Anatomía
```
Label *
┌─────────────────────────────────┐
│ [leading icon?]  placeholder    │ [trailing icon?]
└─────────────────────────────────┘
Helper text o Error text
```

### Specs

| Propiedad | Valor |
|---|---|
| Altura | `control.md` — 44px |
| Padding horizontal | `space.4` — 16px |
| Border radius | `radius.sm` — 8px |
| Border default | `1px solid border.default` |
| Border focus | `2px solid border.focus` |
| Border error | `2px solid status.error` |
| Gap label → input | `space.2` — 8px |
| Gap input → helper | `space.1` — 4px |
| Tipografía label | `Label` — 14px / 600 |
| Tipografía input | `Body` — 16px / 400 |
| Tipografía helper/error | `Body small` — 14px / 400 |

### Estados

| Estado | Visual |
|---|---|
| `default` | Borde `border.default`, fondo `surface.default` |
| `hover` | Borde `border.default` + `shadow.xs` |
| `focus` | Borde 2px `theme.primary` + `shadow.xs` |
| `disabled` | Fondo `surface.default` en opacity 0.5, texto `text.disabled`, no interactivo |
| `error` | Borde 2px `status.error` + ícono de error trailing + error text en `status.error` |
| `success` | Borde `status.success` + ícono check trailing |

### Reglas do / don't
- **Do:** mostrar el label siempre visible encima del campo.
- **Do:** mostrar el error text inmediatamente tras la validación, no solo al submit.
- **Don't:** usar el placeholder como label — desaparece al escribir.
- **Don't:** mostrar error solo con borde rojo — siempre incluir texto descriptivo.

### Variantes especiales
- **Textarea:** mismas reglas, altura mínima `88px`, `resize: vertical`.
- **Search input:** ícono de búsqueda leading; botón de limpiar trailing aparece cuando `value !== ''`; spinner leading en estado loading.
- **Password:** ícono de ojo trailing para toggle de visibilidad; nunca deshabilitar el toggle.

---

## 8.5b Number Input — especificación

Input numérico con controles de incremento/decremento integrados. Reemplaza el `<input type="number">` nativo — estandariza la apariencia, el step y los estados de error entre plataformas.

### Cuándo usar

Usar Number Input cuando el valor es numérico, tiene un rango razonablemente acotado y el usuario se beneficia de ajustar el valor en pasos sin tener que escribir. Ejemplos: cajas, pallets, temperatura, hectáreas, porcentaje. Para valores muy grandes sin límite claro (ej: código de cliente) usar Input text normal.

### Anatomía

```
┌──────────┬───────────────────────────┬──────────┐
│    −     │    1,200    cajas         │    +     │  ← control.md (44px)
└──────────┴───────────────────────────┴──────────┘
  stepper       valor (centrado,           unidad
  button        tabular-nums)            (opcional)
```

Los botones stepper ocupan el ancho del control (`control.md` = 44px). El valor se alinea al centro con `font-variant-numeric: tabular-nums`. La unidad es un texto fijo trailing antes del botón `+`.

### Tamaños

| Token | Altura | Stepper width | Font size | Cuándo usar |
|---|---|---|---|---|
| `sm` | `control.sm` — 36px | 36px | 13px | Filtros compactos en desktop |
| `md` | `control.md` — 44px | 44px | 15px | **Default** |
| `lg` | `control.lg` — 52px | 52px | 17px | KPIs prominentes, CTAs de cantidad |

### Specs del stepper button

| Estado | Visual |
|---|---|
| `default` | Fondo `background.subtle`, color `text.secondary` |
| `hover` | Fondo `theme.primary.soft`, color `theme.primary` |
| `active` | Fondo `theme.primary`, color `theme.onPrimary` |
| `disabled` | `opacity: 0.4`, `cursor: not-allowed` |

Separador entre stepper y campo: `1px solid border.subtle`.

### Limite visual

Cuando el valor se acerca al máximo definido (≤ 10% del rango restante), mostrar un contador de ayuda debajo del input:

| Situación | Color del contador | Ejemplo |
|---|---|---|
| Normal | `text.disabled` | `190 / 200 — quedan 10` |
| Cercano al límite | `status.warning` | `195 / 200 — quedan 5` |
| En el límite | `status.error` + botón `+` disabled | `200 / 200 — límite alcanzado` |

### Estados

| Estado | Visual |
|---|---|
| `default` | Borde `border.default`, fondo `surface.default` |
| `focus` | Borde 2px `theme.primary` + glow `var(--fk-theme-primary-glow)` |
| `error` | Borde 2px `status.error` + ícono de error en el campo + error text debajo |
| `disabled` | `opacity: 0.5`, fondo `background.subtle`, botones no interactivos |

### Specs

| Propiedad | Valor |
|---|---|
| Altura | Según size — `control.sm / md / lg` |
| Ancho stepper | Igual a la altura del control |
| Separador stepper | `1px solid border.subtle` |
| Borde contenedor | `1px solid border.default`, `radius.sm` |
| Input text-align | `center` |
| Input font | `font-variant-numeric: tabular-nums`, `font-weight: 500` |
| Unidad tipografía | `Caption` — 12px, `text.secondary` |
| Paso default | `1` (configurable via `step`) |
| Decimales | Según `step` (ej: `step=0.5` → 1 decimal) |

### Casos de uso Freshkampo

| Campo | Step | Min | Max | Unidad |
|---|---|---|---|---|
| Cajas a exportar | 10 | 0 | — | cajas |
| Pallets por contenedor | 1 | 1 | 40 | pallets |
| Temperatura de bodega | 0.5 | -10 | 25 | °C |
| Superficie de finca | 0.5 | 0.5 | 1000 | ha |
| Porcentaje de humedad | 1 | 0 | 100 | % |

### Reglas do / don't

- **Do:** usar `step` semánticamente — el step debe reflejar la granularidad real del dato.
- **Do:** mostrar la unidad siempre que el campo no sea completamente obvio por el contexto.
- **Do:** bloquear el botón `+` cuando se alcanza el `max` y mostrar el límite visual.
- **Don't:** usar Number Input para IDs, códigos o números que no se incrementan/decrementan.
- **Don't:** usar `step=1` para valores decimales — el usuario no podrá llegar a 4.5 pulsando `+`.
- **Don't:** mostrar Number Input en mobile sin asegurarse de que los botones tengan mínimo 44×44px.

---

## 8.5c Tag Input — especificación

Input que permite agregar múltiples valores de texto libre como chips removibles. A diferencia del Combobox multi-select (§8.6b), el Tag Input **no requiere que los valores existan en una lista cerrada** — el usuario puede escribir cualquier valor y confirmarlo.

### Diferencia clave vs Combobox multi-select

| | Tag Input | Combobox multi-select |
|---|---|---|
| **Valores** | Texto libre — cualquier valor | Solo opciones de una lista |
| **Sugerencias** | Opcionales (complemento) | Obligatorias (es la fuente) |
| **Validación** | Solo formato (longitud, duplicados) | Debe existir en el catálogo |
| **Uso típico** | Etiquetas, variedades, palabras clave | Regiones de una lista, calibres definidos |

### Anatomía

```
┌──────────────────────────────────────────────────────┐
│  [Tag A ×]  [Tag B ×]  [Tag C ×]  [____________]  3/5│
└──────────────────────────────────────────────────────┘
                                     ↑ input    ↑ contador
```

El input de texto ocupa el espacio restante. El campo crece verticalmente cuando los tags desbordan el ancho.

### Variantes de color del tag

| Variante | Fondo | Color | Cuándo usar |
|---|---|---|---|
| `default` | `theme.primary.soft` | `theme.primary` | Uso general, tags neutros |
| `success` | `status.success.soft` | `status.success` | Tags de estado positivo (certificaciones) |
| `warning` | `status.warning.soft` | `status.warning` | Tags de alerta o revisión |
| `error` | `status.error.soft` | `status.error` | Tags problemáticos o bloqueados |
| `neutral` | `border.subtle` | `text.secondary` | Tags archivados o inactivos |

### Specs del tag chip

| Propiedad | Valor |
|---|---|
| Altura aproximada | `26px` (auto, según font) — solo desktop |
| Padding | `3px 6px 3px 9px` (más espacio izquierdo) |
| Border radius | `radius.sm` — 8px |
| Tipografía | 13px / 500 |
| Gap entre tags | `space.1` — 4px |
| Botón `×` visual | `14×14px`, `opacity: 0.6` → `1.0` en hover |
| Botón `×` touch target | **mínimo `44×44px`** — ampliar con `padding` invisible en mobile |
| Max-width del tag | `200px` (label truncado con ellipsis) |

> **Touch target en mobile:** el botón `×` visualmente es 14×14px, pero en pantallas táctiles debe tener un área clickeable de mínimo 44×44px. Lograr con `padding: 15px` en el botón y `margin: -15px` compensatorio para no alterar el layout del chip. En web desktop este requisito no aplica.

### Confirmación de tag

Un tag se confirma y agrega cuando el usuario:
1. Presiona `Enter`
2. Escribe una coma `,`
3. Hace click fuera del input (on blur) — opcional, configurable

El tag no se confirma si: está vacío, ya existe (duplicado), o supera la longitud máxima.

### Contador y límite

Cuando `maxTags` está definido:
- Mostrar `n/max` en `text.disabled` en el trailing del input
- Al llegar a `maxTags - 2`: contador en `status.warning`
- Al llegar al `maxTags`: contador en `status.error` + input deshabilitado

### Sugerencias (opcional)

Si se pasa `suggestions`, mostrar un panel debajo con opciones filtradas mientras el usuario escribe. Usa los mismos estilos de panel y opción que el Combobox (§8.6b). Las sugerencias son complemento — el usuario siempre puede confirmar un valor que no aparezca en ellas.

### Comportamiento de teclado

| Tecla | Acción |
|---|---|
| `Enter` / `,` | Confirmar el texto actual como tag |
| `Backspace` (input vacío) | Eliminar el último tag |
| `Escape` | Limpiar el texto del input sin confirmar |
| `↑` / `↓` | Navegar sugerencias (si el panel está abierto) |

### Estados del contenedor

| Estado | Visual |
|---|---|
| `default` | Borde `border.default`, fondo `surface.default` |
| `focus` | Borde 2px `theme.primary` + glow `var(--fk-theme-primary-glow)` |
| `error` | Borde 2px `status.error` + error text debajo |
| `disabled` | `opacity: 0.5`, fondo `background.subtle`, tags y input no interactivos |

### Specs del contenedor

| Propiedad | Valor |
|---|---|
| Min-height | `control.md` — 44px |
| Padding | `5px 8px` |
| Gap entre elementos | `space.1` — 4px |
| Border radius | `radius.sm` — 8px |
| Borde default | `1px solid border.default` |
| Input mínimo | `min-width: 80px` |
| Input tipografía | `Body` — 14px / 400 |

### Reglas do / don't

- **Do:** confirmar el tag en blur cuando el usuario cambia de campo — no perder el texto escrito.
- **Do:** mostrar un mensaje de error específico si el tag es duplicado: "Ya agregaste este valor".
- **Do:** permitir máximo `maxLength` caracteres por tag para evitar tags desbordados.
- **Don't:** usar Tag Input cuando los valores deben venir de un catálogo — usar Combobox multi-select.
- **Don't:** usar tags de más de 3–4 palabras — el Tag Input es para etiquetas cortas.
- **Don't:** ocultar el contador de límite hasta que se llegue al máximo — mostrarlo desde el inicio como referencia.

---

## 8.5d PhoneInput — especificación (v2.1)

Campo de teléfono compuesto: selector de código de país (bandera + `+dial code`) a la izquierda,
dígitos locales a la derecha. El usuario nunca escribe el código de país manualmente — solo sus
dígitos locales. Patrón recurrente en formularios de onboarding/perfil; documentado aquí a partir de
la implementación de referencia en `fe-GrowersApp-react/src/design-system/components/PhoneInput.tsx`
y `CountryCodePicker.tsx`.

### Anatomía

```
┌──────────┬──────────────────────────────┐
│ 🇲🇽 +52 ⌄ │  55 1234 5678                │
└──────────┴──────────────────────────────┘
  ↑ CountryCodePicker         ↑ TextInput, solo dígitos,
    (widget izquierdo,          máximo digitLength del país
    abre lista de países         seleccionado
    en BottomSheet / popover)
```

### Props

| Prop | Tipo | Descripción |
|---|---|---|
| `label` | `string` | Label opcional sobre el campo |
| `localNumber` | `string` | Dígitos locales (sin código de país) |
| `onChangeLocalNumber` | `(digits: string) => void` | Solo dígitos — el componente limpia cualquier caracter no numérico y trunca a `digitLength` del país activo |
| `country` | `CountryOption` | País seleccionado — ver tipo abajo |
| `onChangeCountry` | `(country: CountryOption) => void` | Cambia el país activo |
| `error` | `string` | Mensaje de error — pinta el borde en `status.error` con `2px` |

### Tipo `CountryOption`

```typescript
interface CountryOption {
  id: string;          // 'mx' | 'us' | 'ca' — extender según mercados del proyecto
  dialCode: string;     // sin '+' — el componente lo agrega al renderizar
  flag: string;         // emoji de bandera
  nameKey: string;      // clave i18n del nombre del país
  digitLength: number;  // dígitos locales esperados — valida longitud y trunca el input
}
```

### Comportamiento

- **Selector de país:** botón con bandera + `+dialCode` que abre la lista de países completa (BottomSheet en mobile; popover/dropdown en web) — nunca un `<select>` nativo, para mantener bandera + nombre visibles.
- **Dígitos locales:** el campo de texto solo acepta `[0-9]`; cualquier otro caracter se descarta al tipear. Si el usuario pega un número que incluye el código de país, el componente lo detecta (`digits.startsWith(country.dialCode)`) y lo recorta automáticamente.
- **Persistencia del país:** el último país seleccionado se recuerda entre sesiones (almacenamiento clave-valor del dispositivo) y se rehidrata al montar — el usuario no vuelve a elegir su país cada vez que abre el formulario, salvo que quiera cambiarlo.
- **Validación de longitud:** el máximo de dígitos depende de `country.digitLength` — cambiar de país puede cambiar cuántos dígitos son válidos.

### Tokens del Design System usados

| Token | Uso |
|---|---|
| `control.lg` | Altura mínima del campo compuesto |
| `radius.sm` | Radio del contenedor (aplicado solo a las esquinas externas del selector de país) |
| `border.default` / `status.error` | Borde en estado normal / error (`2px` en error) |
| `surface.alt` | Fondo del selector de país (lo distingue visualmente del campo de texto) |
| `space.1` / `space.3` / `space.4` | Gaps internos y padding horizontal |

### Accesibilidad

- El botón selector de país expone `accessibilityLabel` con el país y código completos (ej. "Seleccionar país: México +52"), no solo la bandera.
- El campo de texto usa `accessibilityLabel` igual al `label` visible, o un fallback i18n si no hay label.
- Respeta el techo de escala de fuente de §11.2 (`maxFontSizeMultiplier` en RN / `clamp()` en web).

### Do / Don't

| ✅ Do | ❌ Don't |
|---|---|
| Recordar el último país elegido entre sesiones | Reiniciar siempre al país default sin razón |
| Validar y truncar dígitos según `country.digitLength` | Permitir longitud arbitraria de dígitos locales |
| Mostrar bandera + código en el selector, no solo el código | Usar un `<select>` nativo de texto plano para el país |
| Limpiar caracteres no numéricos al tipear, no al enviar | Validar el formato solo al hacer submit |

---

## 8.6 Select — especificación

### Anatomía
```
Label *
┌────────────────────────────────────────┐
│ Opción seleccionada              [▾]   │
└────────────────────────────────────────┘
```
El mismo estilo visual que Input. El ícono `▾` es siempre trailing y fijo.

### Specs
Idénticas a Input (altura, padding, bordes, tipografía). El panel de opciones:

| Propiedad | Valor |
|---|---|
| Fondo del panel | `surface.elevated` |
| Sombra del panel | `shadow.md` |
| Border radius del panel | `radius.md` — 12px |
| Altura de cada opción | `control.md` — 44px |
| Padding de opción | `space.4` horizontal |
| Opción active | Fondo `theme.primary.soft`, texto `theme.primary` |
| Z-index del panel | `z.dropdown` — 100 |

### Reglas do / don't
- **Do:** agregar un placeholder ("Selecciona una opción") como primera opción no seleccionable.
- **Don't:** usar Select para listas de más de 10 opciones sin campo de búsqueda interno.
- **Don't:** agrupar opciones sin separador visual cuando hay más de 6 items.

---

## 8.6b Combobox / Autocomplete — especificación

El Combobox extiende visualmente al Select (§8.6) agregando búsqueda por texto, selección múltiple y soporte para datos remotos. Es **un solo componente con dos modos** — la API y los tokens son idénticos; solo cambia la fuente de datos y el momento en que aparece el panel.

### Los dos modos

| | `mode="local"` (Combobox) | `mode="async"` (Autocomplete) |
|---|---|---|
| **Fuente de datos** | Array local, ya cargado | API / servidor |
| **Cuándo filtra** | Inmediato al escribir | Después de ≥ 2 chars + debounce 300ms |
| **Cuándo abre el panel** | Al hacer focus (aunque el campo esté vacío) | Solo al recibir respuesta del servidor |
| **Spinner de búsqueda** | No | Sí — trailing en el input mientras busca |
| **Umbral orientativo** | ≤ 50 opciones | > 50 o tamaño desconocido |
| **Ejemplos Freshkampo** | Región, calibre, tipo de documento, inspector del equipo | Finca por nombre, lote, cliente SAP, dirección |

> **Cuándo usar Combobox en lugar de Select:** cuando hay más de 10 opciones y el usuario se beneficia de filtrar escribiendo. Para ≤ 10 opciones sin búsqueda, usar Select (§8.6).

### Anatomía

```
Label *
┌──────────────────────────────────────────────┐
│ [🔍]  Texto de búsqueda / valor seleccionado  [×] [▾] │  ← input wrap (44px)
└──────────────────────────────────────────────┘
Helper text o error text

    ┌──────────────────────────────────────┐  ← panel (surface.elevated + shadow.lg)
    │  GRUPO (opcional)                    │  ← group label (Overline, background.subtle)
    │  ────────────────────────────────── │
    │  [leading?]  Opción A    [meta?] [✓]│  ← option (44px)
    │  [leading?]  Opción B              │
    │  ──────────────────────────────── │  ← divider
    │  Sin resultados / Cargando…        │  ← empty / loading state
    └──────────────────────────────────────┘
```

- El botón `×` (clear) aparece solo cuando hay valor o texto escrito.
- El chevron `▾` rota 180° cuando el panel está abierto.
- El ícono de lupa es leading fijo — comunica que el campo es buscable.

### Multi-select

Cuando `multiple={true}`, los valores seleccionados se muestran como chips (tags) dentro del input. El campo de texto sigue disponible para seguir filtrando.

```
┌────────────────────────────────────────────┐
│  [18mm+ ×]  [20mm+ ×]  [_______]           │  ← tags + input inline
└────────────────────────────────────────────┘
```

Cada tag usa: `background: theme.primary.soft` · `color: theme.primary` · `radius.sm` · botón `×` para eliminar.

### Opciones con metadata

Las opciones pueden tener una segunda línea de información (`meta`) y un elemento leading (avatar, icon box):

```
┌───────────────────────────────────────────┐
│  [CM]  Carlos Meneses                     │  ← avatar + título
│        Inspector · 12 visitas este mes    │  ← meta (Caption, text.secondary)
└───────────────────────────────────────────┘
```

### Resaltado de coincidencia (match highlight)

El texto que coincide con la búsqueda se resalta visualmente en cada opción:

| Propiedad | Valor |
|---|---|
| Fondo del fragmento | `theme.primary.soft` |
| Color del texto | `theme.primary` |
| Font weight | `600` |
| Border radius | `2px` |

### Specs del input

| Propiedad | Valor |
|---|---|
| Altura | `control.md` — 44px |
| Padding horizontal | `space.3` — 12px |
| Borde default | `1px solid border.default` |
| Borde focus | `2px solid theme.primary` + glow `var(--fk-theme-primary-glow)` |
| Borde error | `2px solid status.error` |
| Border radius | `radius.sm` — 8px |
| Ícono lupa | `MagnifyingGlassIcon` 16px, `text.secondary` |
| Ícono clear `×` | 12px, `text.disabled` — aparece si `value !== ''` |
| Chevron | `ChevronDownIcon` 16px, rota 180° al abrir |
| Spinner async | `Spinner sm` (16px) trailing, `variant="primary"` |

### Specs del panel

| Propiedad | Valor |
|---|---|
| Fondo | `surface.elevated` |
| Sombra | `shadow.lg` |
| Border radius | `radius.md` — 12px |
| Border | `1px solid border.subtle` |
| Offset desde el input | `4px` |
| Max-height | `280px` (scroll interno) |
| Z-index | `z.dropdown` — 100 |
| Altura de opción | `control.md` — 44px |
| Padding de opción | `space.3` horizontal |
| Fondo opción hover | `theme.primary.soft` |
| Color opción hover | `theme.primary` |
| Check opción seleccionada | `CheckIcon` 16px, `theme.primary` |
| Group label | `Overline`, `background.subtle`, `sticky top:0` |
| Animación apertura | `opacity + translateY(-4px→0)` `200ms` `motion.easing.decelerate` |

### Estados del componente

| Estado | Visual |
|---|---|
| `default` | Borde `border.default`, fondo `surface.default` |
| `hover` | `shadow.xs` |
| `focus` | Borde 2px `theme.primary` + glow |
| `loading` (async) | Spinner trailing en el input |
| `disabled` | `opacity: 0.5`, fondo `background.subtle`, no interactivo |
| `error` | Borde 2px `status.error` + ícono de error trailing + error text debajo |

### Estados del panel

| Estado | Visual |
|---|---|
| `loading` | Spinner centrado + texto "Buscando…" |
| `no results` | Ícono lupa `16px` + texto "Sin resultados para 'X'" centrado en el panel — versión compacta del patrón Empty state (§8.24), sin CTA. El término buscado siempre se muestra entre comillas. |
| `error de red` | Ícono advertencia `16px` + "Error al buscar." + link "Reintentar" inline — no usar el empty state completo; el panel debe ser liviano. |

### Comportamiento de teclado

| Tecla | Acción |
|---|---|
| `↓` / `↑` | Navegar entre opciones del panel |
| `Enter` | Seleccionar opción resaltada |
| `Escape` | Cerrar panel, mantener valor actual |
| `Tab` | Cerrar panel y mover foco al siguiente elemento |
| `Backspace` (multi) | Eliminar el último tag si el input está vacío |

### Accesibilidad

```tsx
<div role="combobox" aria-expanded={isOpen} aria-haspopup="listbox"
     aria-owns="combobox-panel" aria-autocomplete="list">
  <input
    aria-controls="combobox-panel"
    aria-activedescendant={highlightedId}
    aria-label={label}
  />
</div>
<ul id="combobox-panel" role="listbox">
  {options.map(opt => (
    <li key={opt.id} id={`option-${opt.id}`} role="option"
        aria-selected={selected?.id === opt.id}>
      {opt.label}
    </li>
  ))}
</ul>
```

### Snippet React (estructura de props)

```tsx
interface ComboboxProps<T> {
  // Modo
  mode: 'local' | 'async';
  multiple?: boolean;

  // Datos local
  options?: T[];
  // Datos async
  onSearch?: (query: string) => Promise<T[]>;
  debounceMs?: number;     // default: 300
  minChars?: number;       // default: 2

  // Valor
  value?: T | T[];
  onChange?: (value: T | T[]) => void;

  // Display
  getLabel:  (item: T) => string;
  getValue:  (item: T) => string;
  getMeta?:  (item: T) => string;           // segunda línea en la opción
  getGroup?: (item: T) => string;           // agrupación
  renderLeading?: (item: T) => ReactNode;   // avatar / icon box

  // UI
  label?: string;
  placeholder?: string;
  helperText?: string;
  error?: string;
  disabled?: boolean;
}
```

### Reglas do / don't

- **Do:** usar `mode="local"` para listas ≤ 50 opciones ya disponibles en el cliente.
- **Do:** usar `mode="async"` cuando la búsqueda requiere ir al servidor o la lista supera los 50 ítems.
- **Do:** mostrar siempre el fragmento coincidente resaltado — orienta al usuario sobre por qué aparece ese resultado.
- **Do:** en multi-select, permitir eliminar tags con `×` y con `Backspace` cuando el cursor está al inicio del input.
- **Do:** en `mode="async"`, mostrar el spinner en el trailing del input mientras busca — no bloquear el input.
- **Don't:** usar Combobox para listas de ≤ 10 opciones — usar Select (§8.6) que es más simple.
- **Don't:** abrir el panel de `mode="async"` si el usuario no ha escrito nada — esperar los 2 caracteres mínimos.
- **Don't:** disparar la búsqueda async en cada keystroke — siempre debounce de mínimo 300ms.
- **Don't:** mostrar más de un nivel de grupos en el panel — si hay sub-grupos, aplanar la lista.

---

## 8.7 Checkbox y Radio — especificación

### Specs compartidas

| Propiedad | Valor |
|---|---|
| Tamaño del control | `20 × 20px` |
| Touch target | `44 × 44px` (área clickeable ampliada) |
| Border radius (checkbox) | `radius.xs` — 4px |
| Border radius (radio) | `radius.full` — 50% |
| Borde default | `1.5px solid border.default` |
| Borde checked | `1.5px solid theme.primary` |
| Fondo checked | `theme.primary` |
| Check ícono | Blanco, centrado |
| Gap control → label | `space.3` — 12px |
| Tipografía label | `Body` — 16px |

### Estados

| Estado | Visual |
|---|---|
| `default` | Borde `border.default`, fondo transparente |
| `hover` | Borde `theme.primary`, fondo `theme.primary.soft` |
| `checked` | Fondo `theme.primary`, borde `theme.primary`, check blanco |
| `indeterminate` (checkbox) | Fondo `theme.primary`, guión blanco horizontal |
| `disabled` | Opacity 0.4, cursor `not-allowed` |
| `error` | Borde `status.error` |

### Reglas do / don't
- **Do:** usar Radio cuando la selección es mutuamente excluyente.
- **Do:** usar Checkbox para selección múltiple y acciones de toggle.
- **Don't:** usar Radio con una sola opción — usar Toggle en su lugar.

---

## 8.8 Toggle / Switch — especificación

### Anatomía
```
Label              [  ●  ]   (off)
Label              [●    ]   (on)
```

### Specs

| Propiedad | Valor |
|---|---|
| Ancho del track | `44px` |
| Alto del track | `24px` |
| Border radius del track | `radius.full` |
| Diámetro del thumb | `18px` |
| Track off | `border.default` |
| Track on | `theme.primary` |
| Thumb | `#FFFFFF` con `shadow.xs` |
| Transición | `200ms` `motion.easing.standard` |

### Reglas do / don't
- **Do:** mostrar siempre el label del estado actual si el contexto no es obvio ("Activo" / "Inactivo").
- **Don't:** usar Toggle para acciones destructivas — usar Checkbox con confirmación.

---

## 8.9 Tabs — especificación

### Variantes

| Variante | Uso | Altura |
|---|---|---|
| **Line tabs** | Navegación de secciones de vista | `44px` |
| **Pill tabs** | Filtros inline en dashboards y listas | `34px` |
| **Underline tabs** | Contextos más densos, sin fondo de contenedor | `44px` |

### Specs — Line tabs

| Propiedad | Valor |
|---|---|
| Padding horizontal por tab | `space.4`–`space.5` (16–20px) |
| Indicador activo | `2px` borde inferior `theme.primary` |
| Texto activo | `text.primary` / 600 |
| Texto inactivo | `text.secondary` / 400 |
| Fondo hover | `theme.primary.soft` |
| Border radius del tab | `radius.xs` — 4px (esquinas superiores) |

### Specs — Pill tabs

| Propiedad | Valor |
|---|---|
| Padding horizontal | `space.3`–`space.4` (12–16px) |
| Tab activo | Fondo `theme.primary`, texto `theme.onPrimary` |
| Tab inactivo | Fondo transparente, texto `text.secondary` |
| Border radius | `radius.full` |

### Reglas do / don't
- **Do:** mantener el número de tabs entre 2 y 6. Más de 6 usar un Select o Side nav.
- **Do:** los Pill tabs son para filtrar el mismo conjunto de datos — no para navegar vistas distintas.
- **Don't:** poner íconos en Pill tabs (solo en Line tabs con ícono + label).

---

## 8.10 Card — especificación

### Anatomía
```
┌────────────────────────────────┐   ← radius.lg (16px)
│ [Media / imagen]               │   ← opcional
├────────────────────────────────┤
│ Título (H3 o Body strong)      │   ← padding space.5 (20px)
│ Descripción (Body small)       │
│                                │
│ [Footer / acciones]            │   ← opcional, separado por border.subtle
└────────────────────────────────┘
```

### Variantes

| Variante | Descripción | Sombra |
|---|---|---|
| **Default** | Contenido estático, sin hover | `shadow.sm` |
| **Interactive** | Clickeable, navega a detalle | `shadow.sm` → `shadow.md` en hover |
| **KPI** | Valor numérico prominente + delta | `shadow.sm` |
| **Media** | Imagen o gráfica en el header | `shadow.sm` |
| **Outlined** | Sin sombra, borde `border.subtle` | `none` |

### Specs

| Propiedad | Valor |
|---|---|
| Border radius | `radius.lg` — 16px |
| Padding interno | `space.5` — 20px (desktop); `space.4` — 16px (mobile) |
| Gap entre secciones internas | `space.3` — 12px |
| Fondo | `surface.default` |
| Sombra default | `shadow.sm` |
| Transición hover | `box-shadow` `100ms` `motion.easing.standard` |

### KPI Card — anatomía específica
```
┌────────────────────────────┐
│  Etiqueta (Caption/Overline)│
│  1,234.56    ↑ 12.5%       │  ← H1/H2 + delta badge
│  vs. período anterior      │  ← Body small, text.secondary
└────────────────────────────┘
```

### Reglas do / don't
- **Do:** usar un `role="article"` o `role="region"` con label cuando la card tiene contenido semántico independiente.
- **Don't:** anidar cards interactivas dentro de cards interactivas.
- **Don't:** usar más de 2 acciones en el footer de una card.

---

## 8.11 Badge — especificación

### Anatomía
```
● Label      (con punto de estado)
  12         (solo número)
  Activo     (texto corto)
```

### Variantes y colores

| Variante | Color de fondo | Color de texto | Uso |
|---|---|---|---|
| `success` | `status.success.soft` | `status.success` | Confirmado, activo, aprobado |
| `warning` | `status.warning.soft` | `status.warning` | Pendiente, en revisión |
| `error` | `status.error.soft` | `status.error` | Rechazado, vencido, crítico |
| `info` | `status.info.soft` | `status.info` | Informativo, neutral |
| `neutral` | `border.subtle` | `text.secondary` | Inactivo, archivado |
| `primary` | `theme.primary.soft` | `theme.primary` | Destacado temático |

### Specs

| Propiedad | Valor |
|---|---|
| Alto sm | `20px` |
| Alto md | `28px` |
| Padding horizontal | `space.2` — 8px |
| Border radius | `radius.full` |
| Tipografía | `Caption` — 12px / 500 |
| Punto de estado | `8px` círculo, sin texto |

### Reglas do / don't
- **Do:** mantener el texto del badge en 1–2 palabras máximo.
- **Don't:** usar Badge para acciones — es solo informativo, no interactivo.

---

## 8.12 Chip / Tag — especificación

### Anatomía
```
[ ícono? ]  Label  [ × ]
```

### Variantes

| Variante | Uso | Removable |
|---|---|---|
| **Filter** | Filtros activos en resultados de búsqueda | Sí (`×`) |
| **Category** | Clasificación de contenido, read-only | No |
| **Status** | Estado actual de un ítem | No |
| **Choice** | Grupo de selección tipo pill | Sí (toggle) |

### Specs

| Propiedad | Valor |
|---|---|
| Alto | `32px` |
| Padding horizontal | `space.3` — 12px |
| Gap ícono → texto | `space.1` — 4px |
| Border radius | `radius.sm` — 8px |
| Fondo default | `theme.primary.soft` |
| Texto default | `theme.primary` |
| Fondo hover | `theme.primary` |
| Texto hover | `theme.onPrimary` |
| Tipografía | `Label` — 14px / 600 |

### Reglas do / don't
- **Do:** usar Chips en grupos horizontales con `flex-wrap` para que se adapten al ancho.
- **Don't:** usar Chip donde un Badge es suficiente — Chip es interactivo, Badge no.

---

## 8.13 Alert / Inline message — especificación

### Anatomía
```
┌──────────────────────────────────────────────────┐
│ [ícono]  Título de la alerta                [×]  │
│          Descripción opcional del mensaje.       │
│          [Acción]                                │
└──────────────────────────────────────────────────┘
```

### Variantes

| Variante | Fondo | Borde izq. | Ícono | Uso |
|---|---|---|---|---|
| `success` | `status.success.soft` | `status.success` | ✓ check | Operación exitosa |
| `warning` | `status.warning.soft` | `status.warning` | ⚠ warn | Precaución, acción requerida |
| `error` | `status.error.soft` | `status.error` | ✕ error | Fallo, datos incorrectos |
| `info` | `status.info.soft` | `status.info` | ℹ info | Información contextual |

### Specs

| Propiedad | Valor |
|---|---|
| Borde izquierdo | `4px solid` en el color de variante |
| Border radius | `radius.sm` — 8px |
| Padding | `space.4` — 16px |
| Gap ícono → texto | `space.3` — 12px |
| Tamaño ícono | `20px` |
| Tipografía título | `Body strong` — 16px / 600 |
| Tipografía descripción | `Body small` — 14px / 400 |

### Reglas do / don't
- **Do:** colocar el Alert encima del contenido afectado, no al final de la página.
- **Do:** incluir acción si el usuario puede resolver el problema desde ahí.
- **Don't:** usar Alert como decoración — solo cuando hay feedback real que comunicar.
- **Don't:** mostrar más de 2 Alerts simultáneos en la misma vista.

---

## 8.13b Banner de sistema — especificación

El Banner de sistema comunica el estado global de la aplicación — mantenimientos, degradaciones de servicio, errores críticos o anuncios de producto. A diferencia del Alert inline (§8.13) que es local a una vista o acción, el Banner es **a nivel de app** y persiste mientras el usuario navega entre vistas.

### Diferencia vs Alert inline

| | Alert inline (§8.13) | Banner de sistema |
|---|---|---|
| **Ámbito** | Una vista o sección específica | Toda la aplicación |
| **Trigger** | Acción del usuario (submit, validación) | Estado del sistema (backend, mantenimiento) |
| **Persistencia** | Desaparece al resolver el problema local | Persiste mientras el estado del sistema no cambie |
| **Posición** | Dentro del flujo de contenido | Encima o debajo del topbar, siempre visible |
| **Dismiss** | Siempre permite cerrar | Solo si no es error crítico |

### Variantes

| Variante | Cuándo usar | ¿Dismiss? |
|---|---|---|
| `info` | Mantenimiento programado, actualizaciones, avisos de política | Sí |
| `warning` | Degradación de servicio activa (ej: SAP desconectado), datos desactualizados | Sí |
| `error` | Fallo crítico — el sistema no puede operar con normalidad | **No** — persistente |
| `success` | Restauración de servicio, migración completada exitosamente | Sí (auto-dismiss 8s o manual) |
| `primary` | Anuncios de nueva funcionalidad, comunicaciones de producto | Sí |

> **Regla crítica:** el banner `error` nunca tiene botón de cierre — el usuario no puede ocultar un fallo crítico del sistema. Desaparece solo cuando el servicio se restaura.

### Anatomía

```
┌─────────────────────────────────────────────────────────────────────┐
│ [ícono]  Título breve.  Descripción opcional del estado.  [Acción]  [×] │
└─────────────────────────────────────────────────────────────────────┘
          ↑─── borde inferior 2px en color de variante ───────────────↑
```

El banner es siempre `width: 100%`. Nunca tiene borde lateral ni borde superior — solo el borde inferior comunica la variante.

### Posicionamiento

| Posición | Cuándo | `z-index` |
|---|---|---|
| **Encima del topbar** | Mantenimientos programados futuros — el usuario los ve antes de interactuar | `z.sticky` — 200 |
| **Debajo del topbar** | Errores activos de servicio durante la sesión | `z.sticky` — 200 |
| **Inline** (dentro del contenido) | Avisos contextuales de módulo, no de toda la app | flujo normal |

> **Regla de posición:** banners de mantenimiento *futuro* van encima del topbar — el usuario los lee antes de empezar a trabajar. Banners de error *activo* van debajo del topbar — están ligados a la sesión en curso.

### Densidades

| Densidad | Padding V | Padding H | Descripción |
|---|---|---|---|
| `regular` | `space.3` — 12px | `space.4` — 16px | Con título + descripción + acción |
| `compact` | `space.2` — 8px | `space.4` — 16px | Solo título (sin descripción), para topbars con poco espacio vertical |

### Specs

| Propiedad | Valor |
|---|---|
| Ancho | `100%` del contenedor — siempre full-width |
| Borde inferior | `2px solid` color de variante (compact: `1px`) |
| Border radius | `0` cuando está adosado al topbar / edge · `radius.sm` cuando es inline |
| Ícono | `18px` regular / `16px` compact · color de variante |
| Tipografía título | `Body small` — 14px / 600 |
| Tipografía descripción | `13px` / 400 · `opacity: 0.85` |
| Acción (link) | `13px` / 600 · `text-decoration: underline` · color de variante |
| Botón close | `28×28px` · `opacity: 0.6 → 1` en hover · `radius.xs` |
| Z-index sticky | `z.sticky` — 200 |

### Accesibilidad

```tsx
<div role="region" aria-live="polite" aria-label="Estado del sistema">
  {/* info / warning / success / primary */}
</div>

<div role="alert" aria-live="assertive" aria-label="Error crítico del sistema">
  {/* error — assertive interrumpe lectores de pantalla inmediatamente */}
</div>
```

- `role="region"` + `aria-label` para variantes info, warning, success, primary. **No usar `role="banner"`** — ARIA asigna automáticamente `role="banner"` al `<header>` del documento; añadirlo en un div adicional crea dos landmarks `banner` simultáneos, lo que confunde a lectores de pantalla (JAWS/NVDA reportan ambigüedad en la navegación por landmarks).
- `role="alert"` + `aria-live="assertive"` para la variante `error` — interrumpe al lector de pantalla porque requiere atención inmediata.
- El botón de cierre lleva `aria-label="Cerrar aviso"`.

### Reglas do / don't

- **Do:** máximo 1 banner visible simultáneamente — priorizar por criticidad: `error` > `warning` > `info` > `success` > `primary`.
- **Do:** en la variante `success` de restauración de servicio, auto-dismiss después de 8 segundos — el servicio ya funciona y el aviso no es urgente.
- **Do:** incluir acción cuando el usuario puede hacer algo ("Reintentar", "Ver detalles", "Actualizar ahora").
- **Don't:** usar Banner para feedback de acciones de usuario — usar Alert inline (§8.13) o Toast (§8.15).
- **Don't:** usar Banner para mensajes que solo aplican a una vista — usar Alert inline.
- **Don't:** animar la entrada del Banner con efectos de slide — aparece instantáneamente para no retrasar la comunicación crítica.

---

## 8.14 Modal / Dialog — especificación

### Anatomía
```
   ┌── overlay (surface.overlay) ─────────────────┐
   │  ┌─── modal (radius.xl) ──────────────────┐  │
   │  │  Header: Título               [×]      │  │
   │  ├─────────────────────────────────────────┤  │
   │  │  Body: contenido libre                 │  │
   │  ├─────────────────────────────────────────┤  │
   │  │  Footer: [Cancelar]   [Acción primaria] │  │
   │  └─────────────────────────────────────────┘  │
   └────────────────────────────────────────────── ┘
```

### Tamaños

| Size | Ancho | Uso |
|---|---|---|
| `sm` | `400px` | Confirmaciones simples (eliminar, cerrar sesión) |
| `md` | `560px` | Formularios medianos, detalle de ítem |
| `lg` | `720px` | Formularios complejos, visualización de datos |
| `fullscreen` | `100vw × 100vh` | Solo mobile, equivalente a bottom sheet |

### Specs

| Propiedad | Valor |
|---|---|
| Border radius | `radius.xl` — 20px |
| Sombra | `shadow.lg` |
| Z-index | `z.modal` — 400 |
| Z-index overlay | `z.overlay` — 300 |
| Overlay | `surface.overlay` — `rgba(0,0,0,0.40)` |
| Padding header | `space.5`–`space.6` (20–24px) |
| Padding body | `space.6` (24px) |
| Padding footer | `space.4`–`space.6` (16–24px) |
| Gap footer buttons | `space.3` — 12px |

### Comportamiento
- Se abre con `motion.duration.slow` + `motion.easing.decelerate` (`opacity + scale 0.95→1`).
- Se cierra con `motion.duration.normal` + `motion.easing.accelerate`.
- En mobile (`< md`): siempre `fullscreen` o bottom sheet — nunca modal centrado.
- Cerrar con: botón `×`, `Escape`, click en overlay (excepto en modales de confirmación crítica).
- Foco debe quedar atrapado dentro del modal (`focus trap`) mientras está abierto.

### Reglas do / don't
- **Do:** poner la acción destructiva o principal a la derecha del footer.
- **Don't:** anidar modales — abrir un modal desde otro modal está prohibido.
- **Don't:** usar modal para contenido que podría vivir en una página propia.

---

## 8.15 Toast / Snackbar — especificación

### Anatomía
```
┌────────────────────────────────────────┐
│ [ícono]  Mensaje breve      [Acción]  [×] │
└────────────────────────────────────────┘
```

### Specs

| Propiedad | Valor |
|---|---|
| Ancho mínimo | `280px` |
| Ancho máximo | `480px` |
| Alto | auto, mínimo `52px` |
| Padding | `space.4` horizontal, `space.3` vertical |
| Border radius | `radius.md` — 12px |
| Sombra | `shadow.md` |
| Z-index | `z.toast` — 500 |
| Posición desktop | `bottom-right`, `space.6` desde bordes |
| Posición mobile | `bottom-center`, sobre el safe area |
| Duración default | `4000ms` (auto-dismiss) |
| Duración error | Persistente hasta dismiss manual |
| Animación entrada | Slide up + fade `300ms` `motion.easing.decelerate` |
| Animación salida | Fade out `200ms` `motion.easing.accelerate` |

### Reglas do / don't
- **Do:** máximo 3 toasts simultáneos apilados verticalmente.
- **Do:** incluir acción "Deshacer" cuando aplique (ej: ítem eliminado).
- **Don't:** usar Toast para errores de formulario — usar el error text inline.
- **Don't:** usar Toast para información que el usuario necesita leer — usar Alert.

---

## 8.16 Dropdown / Menu contextual — especificación

### Anatomía
```
[Trigger button]
 ┌──────────────────┐  ← surface.elevated + shadow.md
 │ ☰  Opción uno    │  ← ítem default
 │ ☰  Opción dos    │
 │ ──────────────── │  ← divider
 │ 🗑  Eliminar      │  ← ítem destructivo
 └──────────────────┘
```

### Specs

| Propiedad | Valor |
|---|---|
| Ancho mínimo | `160px` |
| Ancho máximo | `320px` |
| Fondo | `surface.elevated` |
| Sombra | `shadow.md` |
| Border radius | `radius.md` — 12px |
| Padding del panel | `space.2` — 8px vertical |
| Alto de ítem | `control.md` — 44px |
| Padding de ítem | `space.4` horizontal |
| Fondo hover de ítem | `theme.primary.soft` |
| Color de ítem destructivo | `status.error` |
| Z-index | `z.dropdown` — 100 |
| Animación | `opacity + translateY(-4px→0)` `200ms` |

### Tipos de ítem

| Tipo | Descripción |
|---|---|
| Default | Ícono (opcional) + label |
| Destructive | Ícono + label en `status.error` |
| Disabled | Opacity 0.4, no interactivo |
| Divider | `1px` `border.subtle`, sin altura de ítem |
| Group header | `Overline` como etiqueta de grupo, no clickeable |

### Reglas do / don't
- **Do:** cerrar el menú con `Escape`, click fuera, o al seleccionar una opción.
- **Don't:** poner más de 8 ítems sin separadores — considerar sub-menú o Sheet.
- **Don't:** usar el Dropdown para navegación principal.

---

## 8.17 Tooltip — especificación

### Anatomía
```
      ╔════════════════╗
      ║  Texto breve   ║
      ╚════╦═══════════╝
           ▼
    [elemento trigger]
```

### Specs

| Propiedad | Valor |
|---|---|
| Ancho máximo | `240px` |
| Padding | `space.2` vertical, `space.3` horizontal |
| Fondo light | `text.primary` (`#1F2937`) — fondo oscuro contrastante sobre superficie blanca |
| Fondo dark | `surface.elevated` (`#1F2937`) — coincide con superficie flotante en dark |
| Texto | `text.inverse` / `Caption` — 12px |
| Border radius | `radius.sm` — 8px |
| Sombra | `shadow.md` |
| Z-index | `z.tooltip` — 600 |
| Delay de apertura | `400ms` |
| Delay de cierre | `0ms` (cierre inmediato) |
| Posición preferida | `top`, fallback: `bottom`, `left`, `right` |

### Reglas do / don't
- **Do:** usar Tooltip únicamente para información complementaria, nunca para instrucciones críticas.
- **Do:** trigger con `aria-describedby` apuntando al tooltip para accesibilidad.
- **Don't:** poner acciones interactivas dentro de un Tooltip.
- **Don't:** mostrar Tooltip en mobile — usar otro patrón (ej: modal de ayuda, inline text).

---

## 8.18 Avatar — especificación

### Anatomía
```
  Imagen          Iniciales         Ícono genérico
 ┌──────┐         ┌──────┐          ┌──────┐
 │  👤  │         │  DV  │          │  👤  │
 └──────┘         └──────┘          └──────┘
```

### Tamaños

| Size | Dimensión | Uso |
|---|---|---|
| `xs` | `24px` | Listas densas, comentarios |
| `sm` | `32px` | Rows de tabla, metadata |
| `md` | `40px` | Componentes estándar |
| `lg` | `48px` | Cards de perfil |
| `xl` | `64px` | Páginas de perfil |

### Specs

| Propiedad | Valor |
|---|---|
| Border radius | `radius.full` |
| Fondo (iniciales) | Derivado del nombre — hash djb2 del nombre completo `% 7` → índice en la paleta de 7 series de §8.31.1. Algoritmo: `chars.reduce((h, c) => ((h << 5) - h + c.charCodeAt(0)) \| 0, 5381)`. Colores: `['#296199','#607B32','#D97706','#BD4264','#68407B','#51583C','#6B7280']` |
| Tipografía iniciales `sm` | `Caption` — 12px / 600 |
| Tipografía iniciales `md`+ | `Body small` — 14px / 600 |
| Texto de iniciales | Máximo 2 caracteres |
| Avatar group gap | `-space.2` (superpuesto) |

### Fallback order
1. Imagen del usuario (URL)
2. Iniciales calculadas del nombre
3. Ícono genérico de persona

### Reglas do / don't
- **Do:** usar `alt` descriptivo en la imagen o `aria-label` con el nombre del usuario.
- **Don't:** mostrar más de 5 avatares superpuestos sin un contador `+N`.

---

## 8.19 Breadcrumbs — especificación

### Anatomía
```
Inicio  /  Módulo  /  Sub-módulo  /  Página actual
```

### Specs

| Propiedad | Valor |
|---|---|
| Alto | `20px` (texto, no hay contenedor mínimo) |
| Separador | `/` o `>` en `text.disabled` |
| Gap separador | `space.2` — 8px a cada lado |
| Tipografía | `Body small` — 14px / 400 |
| Color ítems navegables | `theme.primary` |
| Color ítem actual | `text.primary` / 600, no clickeable |
| Hover | `text-decoration: underline` |

### Comportamiento de colapso
Cuando hay más de 4 niveles, colapsar los intermedios con `...`:
```
Inicio  /  ...  /  Sub-módulo  /  Página actual
```
El `...` abre un Dropdown con los niveles ocultos al hacer click.

### Reglas do / don't
- **Do:** marcar el ítem actual con `aria-current="page"`.
- **Don't:** incluir el ítem actual como link — es solo texto.
- **Don't:** usar Breadcrumbs en apps de una sola sección sin jerarquía real.

---

## 8.20 Pagination — especificación

### Anatomía
```
[←]  1  2  3  ...  8  9  10  [→]
```

### Specs

| Propiedad | Valor |
|---|---|
| Alto de botón de página | `control.md` — 44px |
| Ancho de botón de página | `44px` (cuadrado) |
| Border radius | `radius.sm` — 8px |
| Página activa | Fondo `theme.primary`, texto `theme.onPrimary` |
| Página hover | Fondo `theme.primary.soft` |
| Elipsis `...` | No clickeable, `text.secondary` |
| Máximo páginas visibles | 7 (1 + ellipsis + 3 centrales + ellipsis + 1) |
| Gap entre páginas | `space.1` — 4px |

### Variante compacta (mobile)
```
[←]   Página 3 de 10   [→]
```
Usar cuando el ancho es menor a `breakpoint.md`.

### Reglas do / don't
- **Do:** incluir siempre la primera y última página visible.
- **Don't:** cambiar el contenido de la tabla sin retroalimentación visual de loading.

---

## 8.21 Progress bar — especificación

### Anatomía
```
Etiqueta (opcional)                    35%
████████████░░░░░░░░░░░░░░░░░░░░░░░░
```

### Variantes

| Variante | Descripción |
|---|---|
| **Determinado** | Progreso conocido, muestra porcentaje |
| **Indeterminado** | Progreso desconocido, animación de desplazamiento |
| **Segmentado** | Múltiples pasos con colores distintos (ej: stacked bar) |

### Specs

| Propiedad | Valor |
|---|---|
| Alto `sm` | `4px` — Sutil, líneas de carga de página |
| Alto `md` | `8px` — Estándar en formularios y procesos |
| Alto `lg` | `12px` — KPI prominente |
| Border radius del track | `radius.full` |
| Color del fill | `theme.primary` |
| Color del track | `border.subtle` |
| Color complete | `status.success` |
| Transición del fill | `width` `300ms` `motion.easing.standard` |

### Reglas do / don't
- **Do:** usar `role="progressbar"` con `aria-valuenow`, `aria-valuemin`, `aria-valuemax`.
- **Don't:** usar Progress bar indeterminado para cargas de más de 3 segundos — considerar Skeleton.

---

## 8.22 Skeleton loader — especificación

### Cuándo usar
- Usar Skeleton cuando la estructura del contenido es conocida y predecible.
- Usar Spinner cuando el tiempo de carga es muy breve (`< 500ms`) o la estructura no es predecible.
- Nunca mostrar ambos simultáneamente.

### Tipos de bloque Skeleton

| Tipo | Dimensión | Uso |
|---|---|---|
| `text-line` | `100% × 14px` | Línea de texto |
| `text-line-short` | `60% × 14px` | Última línea de párrafo |
| `title` | `40% × 20px` | Título o H3 |
| `circle` | `40px × 40px` | Avatar |
| `rectangle` | variable | Imagen, card media, gráfica |

### Specs de animación

```css
@keyframes skeleton-pulse {
  0%, 100% { opacity: 0.4; }
  50%       { opacity: 1.0; }
}

.skeleton {
  background: var(--fk-global-border-subtle);
  border-radius: var(--fk-radius-sm);
  animation: skeleton-pulse 1.4s ease-in-out infinite;
}
```

### Reglas do / don't
- **Do:** replicar la estructura real del componente que está cargando (mismo número de líneas, misma proporción).
- **Don't:** animar el Skeleton con colores temáticos — usar siempre `border.subtle`.

---

## 8.22b Spinner / Loading indicator — especificación

El Spinner es el componente de carga para situaciones donde la estructura del contenido no es predecible o la espera es muy breve. Complementa al Skeleton loader — nunca lo reemplaza cuando la estructura es conocida.

### Cuándo usar Spinner vs Skeleton

| Situación | Patrón correcto | Razón |
|---|---|---|
| Acción de botón (submit, guardar, eliminar) | **Spinner en botón** | No desmonta la UI; confirma que la acción está en curso |
| Búsqueda async / validación de campo | **Spinner inline en input** | La estructura del resultado no se conoce aún |
| Carga breve (`< 500ms`) sin estructura conocida | **Spinner centrado en área** | El flash de skeleton sería más disruptivo que el spinner |
| Carga inicial con estructura predecible | **Skeleton** (no spinner) | El usuario ve la estructura antes que los datos |
| Re-carga de una sección o card | **Overlay spinner** sobre el área | Preserva el layout; no colapsa la vista |
| Spinner de estado en ícono / chip | **Spinner xs–sm inline** | Retroalimentación mínima sin interrumpir el flujo |

> **Regla:** Skeleton cuando la *estructura* del contenido es predecible. Spinner cuando no lo es o la espera es brevísima. **Nunca mostrar ambos simultáneamente en la misma región.**

### Anatomía

```
       ╭──────╮          ← arc animado (stroke: theme.primary)
      ╱        ╲
     │    SVG   │        ← track circular (opacity: 0.25)
      ╲        ╱
       ╰──╌╌──╯

Estructura SVG:
  <circle class="track" />   ← fondo circular de baja opacidad
  <circle class="arc"   />   ← arco de 75% animado en rotación
```

El arco ocupa 75% de la circunferencia (`stroke-dasharray`). La rotación es continua (`360deg linear infinite`). El extremo del arco usa `stroke-linecap: round` para suavizar la punta.

### Tamaños

| Token | Valor | `stroke-width` | Uso principal |
|---|---|---|---|
| `spinner.xs` | `12px` | `2.5px` | Inline en badges, chips, estados compactos |
| `spinner.sm` | `16px` | `2.5px` | Inputs, labels, acciones inline |
| `spinner.md` | `20px` | `2px` | **Default UI** — botón `md`, menú, tabla |
| `spinner.lg` | `24px` | `2px` | Botón `lg`, nav items activos |
| `spinner.xl` | `32px` | `2px` | Overlays de sección, page loader fallback |

> **Regla de correspondencia:** el tamaño del spinner debe coincidir con el token de ícono del mismo nivel (`spinner.md` = `icon.md` = 20px). En botones, el spinner reemplaza al ícono leading y usa el mismo tamaño que ese ícono.

### Variantes de color

| Variante | Token track | Token arc | Cuándo usar |
|---|---|---|---|
| `primary` | `theme.primary.soft` | `theme.primary` | Uso general sobre superficies claras |
| `white` | `rgba(255,255,255,0.25)` | `#FFFFFF` | Sobre fondos `theme.primary` (botón primary en loading) |
| `muted` | `background.subtle` | `text.secondary` | Contextos de baja prioridad, spinners secundarios |
| `success` | `status.success.soft` | `status.success` | Confirmación en progreso (excepcional) |
| `error` | `status.error.soft` | `status.error` | Reintentar en progreso (excepcional) |

> **Dark mode — variantes `success` y `error`:** en dark mode los tracks soft (`#1A2E12`, `#2E100C`) son muy oscuros; los arcos (`#4ABA00` y `#F26450`) dan ~5.1:1 y ~4.8:1 respectivamente — ambos pasan WCAG 1.4.11 (3:1). Si se implementa en un fondo oscuro diferente y el contraste cae, usar `variant="primary"` como fallback garantizado.

> **Nota contraste `muted`:** el arco usa `text.secondary` (#4B5563) sobre `background.subtle` (#F3F4F6), dando **6.87:1** — cumple WCAG 1.4.3 (texto, 4.5:1) y WCAG 1.4.11 (UI, 3:1). El valor anterior `text.disabled` (#9CA3AF) sobre `border.subtle` (#E5E7EB) daba **2.05:1**, por debajo del mínimo de 3:1.

### Estados y comportamiento en botón

El spinner en botón reemplaza al ícono leading. El texto del label **se mantiene visible** para conservar el ancho del contenedor y evitar el salto de layout.

| Variante de botón | Spinner a usar | Ejemplo |
|---|---|---|
| `primary` | `spinner--white` | Botón azul → spinner blanco |
| `secondary` | `spinner--primary` | Botón outline → spinner en `theme.primary` |
| `ghost` | `spinner--primary` | Botón fantasma → spinner en `theme.primary` |
| `destructive` | `spinner--white` | Botón rojo → spinner blanco |

```
Estado loading del botón:
  [ ↻  Guardando ]   ← spinner (xs/md/lg según btn size) + label visible
  pointer-events: none
  opacity: 0.85
```

### Overlay sobre card / sección

Cuando una sección ya tiene contenido visible y necesita re-cargarse, el spinner se superpone con un backdrop semitransparente en lugar de desmontar el contenido.

```
┌────────────────────────────────┐
│  [contenido existente]         │   ← layout preservado
│                                │
│         ↻ (spinner xl)         │   ← centrado sobre backdrop
│                                │
│  [más contenido]               │
└────────────────────────────────┘

Backdrop: background rgba(255,255,255,0.75) light
          background rgba(24,33,47,0.80)    dark
          backdrop-filter: blur(1px)
```

### Specs de animación

```css
@keyframes fk-spin {
  to { transform: rotate(360deg); }
}

.fk-spinner svg {
  animation: fk-spin 800ms linear infinite;
}

/* Movimiento reducido — arc estático, sin rotación */
@media (prefers-reduced-motion: reduce) {
  .fk-spinner svg {
    animation: none;
    /* Arc en posición fija a 135° para indicar estado */
    transform: rotate(135deg);
  }
}
```

### Specs técnicas del SVG

```
stroke-dasharray:  75% de la circunferencia  (arc visible)
stroke-dashoffset: 25% de la circunferencia  (gap inicial)
stroke-linecap:    round
transform-origin:  center
stroke-width:      2.5px (xs–sm) / 2px (md–xl)
```

### Accesibilidad

| Caso | Implementación |
|---|---|
| Spinner standalone (carga de área) | `role="status"` + `aria-label="Cargando"` en el contenedor |
| Spinner en botón | `aria-disabled="true"` en el botón; el texto del label ya comunica el estado |
| Spinner en input | `aria-busy="true"` en el input mientras carga |
| Spinner de overlay | `aria-live="polite"` en la región afectada; anunciar al terminar |

```tsx
// ✅ Spinner standalone accesible
<div role="status" aria-label="Cargando resultados">
  <Spinner size="xl" variant="primary" />
</div>

// ✅ Botón en loading
<button disabled aria-disabled="true">
  <Spinner size="md" variant="white" aria-hidden="true" />
  Guardando
</button>
```

### Snippet React

```tsx
interface SpinnerProps {
  size?: 'xs' | 'sm' | 'md' | 'lg' | 'xl';
  variant?: 'primary' | 'white' | 'muted' | 'success' | 'error';
  'aria-label'?: string;
}

const sizeMap = { xs: 12, sm: 16, md: 20, lg: 24, xl: 32 };
const strokeMap = { xs: 2.5, sm: 2.5, md: 2, lg: 2, xl: 2 };

const trackColor = {
  primary: 'var(--fk-theme-primary-soft)',
  white:   'rgba(255,255,255,0.25)',
  muted:   'var(--fk-global-background-subtle)',
  success: 'var(--fk-global-status-success-soft)',
  error:   'var(--fk-global-status-error-soft)',
};
const arcColor = {
  primary: 'var(--fk-theme-primary)',
  white:   '#FFFFFF',
  muted:   'var(--fk-global-text-secondary)',  // #4B5563 — contraste ≥4.5:1 sobre bg-subtle
  success: 'var(--fk-global-status-success)',
  error:   'var(--fk-global-status-error)',
};

export function Spinner({ size = 'md', variant = 'primary', 'aria-label': label }: SpinnerProps) {
  const px  = sizeMap[size];
  const sw  = strokeMap[size];
  const r   = (px - sw) / 2;
  const c   = px / 2;
  const circ = 2 * Math.PI * r;

  return (
    <span
      role={label ? 'status' : undefined}
      aria-label={label}
      style={{ display: 'inline-flex', flexShrink: 0 }}
    >
      <svg
        width={px} height={px}
        viewBox={`0 0 ${px} ${px}`}
        fill="none"
        style={{ animation: 'fk-spin 800ms linear infinite' }}
        aria-hidden="true"
      >
        {/* Track */}
        <circle
          cx={c} cy={c} r={r}
          stroke={trackColor[variant]}
          strokeWidth={sw}
          strokeOpacity={0.25}
        />
        {/* Arc */}
        <circle
          cx={c} cy={c} r={r}
          stroke={arcColor[variant]}
          strokeWidth={sw}
          strokeLinecap="round"
          strokeDasharray={`${circ * 0.75} ${circ}`}
          strokeDashoffset={circ * 0.25}
          transform={`rotate(-90 ${c} ${c})`}
        />
      </svg>
    </span>
  );
}
```

### Snippet React Native

```tsx
import { Animated, Easing, View } from 'react-native';
import Svg, { Circle } from 'react-native-svg';
import { useEffect, useRef } from 'react';
import { useTheme } from '@/theme/ThemeContext';

const sizeMap   = { xs:12, sm:16, md:20, lg:24, xl:32 } as const;
const strokeMap = { xs:2.5, sm:2.5, md:2, lg:2, xl:2 } as const;

export function Spinner({
  size = 'md',
  variant = 'primary',
}: {
  size?: keyof typeof sizeMap;
  variant?: 'primary' | 'white' | 'muted';
}) {
  const { theme, base } = useTheme();
  const rotation = useRef(new Animated.Value(0)).current;

  useEffect(() => {
    Animated.loop(
      Animated.timing(rotation, {
        toValue: 1,
        duration: 800,
        easing: Easing.linear,
        useNativeDriver: true,
      })
    ).start();
  }, []);

  const spin = rotation.interpolate({ inputRange: [0,1], outputRange: ['0deg','360deg'] });
  const px   = sizeMap[size];
  const sw   = strokeMap[size];
  const r    = (px - sw) / 2;
  const c    = px / 2;
  const circ = 2 * Math.PI * r;

  const arcStroke = variant === 'white' ? '#FFFFFF'
    : variant === 'muted' ? base.color.text.secondary  // contraste ≥4.5:1 sobre bg-subtle
    : theme.primary;
  const trackStroke = variant === 'white' ? 'rgba(255,255,255,0.25)'
    : variant === 'muted' ? base.color.background.subtle
    : theme.primarySoft;  // camelCase de theme.primary.soft en el objeto themes.ts

  return (
    <Animated.View style={{ transform: [{ rotate: spin }] }}
      accessibilityRole="progressbar" accessibilityLabel="Cargando">
      <Svg width={px} height={px} viewBox={`0 0 ${px} ${px}`}>
        <Circle cx={c} cy={c} r={r} stroke={trackStroke}
          strokeWidth={sw} strokeOpacity={0.25} fill="none" />
        <Circle cx={c} cy={c} r={r} stroke={arcStroke}
          strokeWidth={sw} strokeLinecap="round"
          strokeDasharray={[circ * 0.75, circ]}
          fill="none" rotation={-90} origin={`${c},${c}`} />
      </Svg>
    </Animated.View>
  );
}
```

### Reglas do / don't

- **Do:** usar el wrapper `Spinner` del proyecto — no animar SVGs crudos directamente.
- **Do:** en botón primary loading → `variant="white"`; en secondary/ghost → `variant="primary"`.
- **Do:** mantener el texto del label visible cuando el spinner está dentro de un botón.
- **Do:** respetar `prefers-reduced-motion` — el arc queda estático sin rotación.
- **Don't:** mostrar Spinner y Skeleton simultáneamente en la misma región.
- **Don't:** usar Spinner para cargas que superan los `8 segundos` — agregar mensaje de progreso.
- **Don't:** usar colores hardcodeados en el Spinner — siempre pasar `variant` con token semántico.
- **Don't:** colocar más de un Spinner visible simultáneamente en la misma vista (excepto en filas de tabla individuales).

---

## 8.22c Accordion / Collapsible — especificación

El Accordion permite revelar y ocultar secciones de contenido progresivamente. Reduce la carga cognitiva en vistas densas al priorizar la información más relevante y permitir al usuario expandir lo que necesita.

### Cuándo usar Accordion

| Situación | Usar | No usar |
|---|---|---|
| Vista con múltiples secciones de igual jerarquía | ✓ | |
| Formulario con secciones de validación por bloque | ✓ | |
| FAQ / ayuda contextual inline | ✓ | |
| Side nav con sub-secciones colapsables | ✓ | |
| Contenido crítico que el usuario *siempre* debe ver | | ✗ — mostrar directo |
| Solo hay 1–2 secciones | | ✗ — mostrar directo |
| El contenido anidado requiere un flujo de 4+ pasos | | ✗ — usar Stepper |

### Variantes

| Variante | Descripción | Uso recomendado |
|---|---|---|
| **Default (bordered)** | Lista con borde contenedor y separadores entre ítems | Secciones de formulario, detalle de registro |
| **Card** | Cada ítem es una card independiente con `shadow.sm` y gap entre ellas | Módulos de detalle, paneles de dashboard |
| **Flush** | Sin bordes laterales, separadores horizontales únicamente | FAQ, contenido inline dentro de una sección ya contenida |
| **Filled + Accent** | Trigger con fondo `theme.primary.soft` al abrir + barra izquierda `3px` | Side nav con sub-secciones, navegación lateral |

### Anatomía

```
┌──────────────────────────────────────────────┐  ← borde contenedor (default)
│  Label del ítem                         [▾]  │  ← trigger (44px) — cerrado
├──────────────────────────────────────────────┤
│  Label del ítem activo                  [▴]  │  ← trigger abierto (color theme.primary)
│─────────────────────────────────────────────│  ← separador border.subtle
│  Contenido del panel                         │  ← content panel
│                                              │
└──────────────────────────────────────────────┘
```

El chevron (`ChevronDownIcon` 16px) rota 180° al abrir. La apertura anima `max-height` de `0` a su valor natural.

### Comportamiento de apertura

| Modo | Descripción | Cuándo usar |
|---|---|---|
| **Multi** (default) | Varios ítems pueden estar abiertos simultáneamente | Formularios, detalles de registro |
| **Single** | Solo un ítem abierto a la vez — abrir uno cierra el anterior | FAQ, navegación lateral, listas de selección |

> **Regla:** el modo `single` se activa via prop en el componente raíz (`<Accordion type="single">`). El modo `multi` es el default.

### Specs

| Propiedad | Valor |
|---|---|
| Altura del trigger — regular | `control.md` — 44px |
| Altura del trigger — compact | `control.sm` — 36px · **solo en desktop** |
| Padding horizontal del trigger | `space.4` — 16px |
| Gap ícono → label en trigger | `space.3` — 12px |
| Chevron | `ChevronDownIcon` 16px — rota 180° al abrir |
| Animación de apertura | `max-height 0 → 2000px` · `200ms` · `motion.easing.standard` |
| Animación del chevron | `transform rotate` `200ms` `motion.easing.standard` |
| Padding del content panel | `space.4` — 16px (compact: `space.3` — 12px) |
| Separador content / trigger | `1px solid border.subtle` |
| Fondo trigger hover | `background.subtle` |
| Fondo trigger activo (filled) | `theme.primary.soft` |
| Color texto / chevron trigger activo | `theme.primary` |
| Accent bar izquierda (filled) | `3px solid theme.primary` |
| Borde contenedor (default) | `1px solid border.default`, `radius.md` |
| Sombra por ítem (card) | `shadow.sm` |
| Gap entre ítems (card) | `space.2` — 8px |
| Focus ring | `2px solid border.focus`, `outline-offset: -2px` |

### Estados semánticos (formularios multi-sección)

Cuando el Accordion se usa para agrupar secciones de un formulario con validación por bloque, cada ítem puede comunicar su estado:

| Estado | Indicador visual | Detalle |
|---|---|---|
| `complete` | Dot `status.success` + label "Completo" en `status.success` | Trigger cerrado por defecto |
| `pending` | Dot `status.warning` + label "Pendiente" en `status.warning` | Trigger abierto por defecto |
| `error` | Dot `status.error` + badge de conteo de errores | Trigger abierto por defecto |
| `default` | Sin indicador adicional | Estado neutral |

### Estados del trigger

| Estado | Visual |
|---|---|
| `default` (cerrado) | Borde `border.default`, fondo `surface.default`, texto `text.primary` |
| `hover` | Fondo `background.subtle` |
| `open` | Texto y chevron en `theme.primary`; filled → fondo `theme.primary.soft` + accent bar |
| `disabled` | `opacity: 0.4`, `cursor: not-allowed`, no interactivo |
| `focus-visible` | `outline: 2px solid border.focus`, `outline-offset: -2px` |

### Accesibilidad

- El trigger es un `<button>` con `aria-expanded="true|false"`.
- El panel tiene `id` referenciado por `aria-controls` en el trigger.
- El contenedor raíz usa `role="list"` cuando los ítems son semánticamente una lista.
- Navegación por teclado: `Tab` mueve entre triggers, `Enter`/`Space` abre/cierra, `Escape` cierra el ítem activo y devuelve el foco al trigger.

```tsx
<button
  aria-expanded={isOpen}
  aria-controls={`panel-${id}`}
  onClick={() => toggle(id)}
>
  {label}
  <ChevronDownIcon aria-hidden="true" />
</button>
<div
  id={`panel-${id}`}
  role="region"
  aria-labelledby={`trigger-${id}`}
  hidden={!isOpen}
>
  {children}
</div>
```

### Snippet React

```tsx
interface AccordionItemProps {
  id: string;
  label: React.ReactNode;
  children: React.ReactNode;
  defaultOpen?: boolean;
  disabled?: boolean;
  badge?: number | string;
  status?: 'complete' | 'pending' | 'error' | 'default';
}

interface AccordionProps {
  type?: 'single' | 'multi';
  variant?: 'default' | 'card' | 'flush' | 'filled';
  size?: 'regular' | 'compact';
  children: React.ReactNode;
}

// El componente raíz gestiona el estado abierto/cerrado
// y pasa el modo (single/multi) a cada AccordionItem via Context.
```

### Reglas do / don't

- **Do:** respetar `prefers-reduced-motion` — cuando está activo, mostrar el panel inmediatamente (sin `max-height` transition) y el chevron sin rotación animada.
- **Do:** usar modo `single` en FAQ y navegación lateral — evita que el usuario pierda contexto de qué sección estaba leyendo.
- **Do:** en formularios multi-sección, abrir por defecto el primer ítem con errores o el siguiente pendiente.
- **Do:** mostrar el número de errores o ítems pendientes en el badge del trigger cuando el panel está cerrado.
- **Do:** usar variante `flush` cuando el Accordion está dentro de una card — evita doble borde.
- **Don't:** anidar Accordions dentro de Accordions — máximo un nivel de profundidad.
- **Don't:** poner contenido crítico detrás de un Accordion cerrado por defecto si el usuario necesita verlo para completar una tarea.
- **Don't:** usar Accordion para ocultar errores de formulario — los errores deben ser visibles inmediatamente.
- **Don't:** animar con `height: auto` directamente — usar `max-height: 2000px` como valor de destino (suficiente para cualquier panel) o la API de animación del framework (`Animated.timing`, `framer-motion layout`). Un valor demasiado alto (p.ej. `9999px`) produce lag perceptible porque la función de easing escala linealmente al tiempo de expansión real.

---

## 8.23 Stepper — especificación

### Anatomía — Horizontal (desktop)
```
  ●─────────────○─────────────○─────────────○
  1. Datos      2. Revisión   3. Documentos  4. Confirmar
  Completo      Activo        Pendiente      Pendiente
```

### Anatomía — Vertical (mobile)
```
  ● 1. Datos personales          Completo
  │
  ◉ 2. Revisión                  Activo
  │
  ○ 3. Documentos                Pendiente
```

### Estados del paso

| Estado | Indicador | Color |
|---|---|---|
| `upcoming` | Número / círculo vacío | `border.default` |
| `current` | Número en círculo lleno | `theme.primary` |
| `complete` | Ícono check | `status.success` |
| `error` | Ícono `×` | `status.error` |

### Specs

| Propiedad | Valor |
|---|---|
| Diámetro del indicador | `32px` |
| Línea conectora color | `border.subtle` (upcoming), `status.success` (complete) |
| Grosor de línea | `2px` |
| Tipografía label | `Label` — 14px / 600 |
| Tipografía sub-label | `Body small` — 14px / 400 |

### Reglas do / don't
- **Do:** usar Stepper vertical en mobile siempre.
- **Do:** permitir volver a pasos anteriores completados (no bloqueados).
- **Don't:** usar más de 6 pasos — dividir en secciones o flujos separados.

---

## 8.24 Empty state — patrón

El Empty state no es un componente atómico sino un patrón compuesto. Su propósito es orientar al usuario cuando no hay contenido que mostrar.

### Anatomía
```
       [ilustración o ícono 48px]

       Título descriptivo (H3)
       Descripción opcional de qué hacer  (Body small, text.secondary)

       [CTA principal — opcional]
```

### Tipos de empty state

| Tipo | Cuándo | CTA |
|---|---|---|
| **No data** | La tabla / lista está vacía, aún no hay datos | "Crear [entidad]" |
| **No results** | Búsqueda o filtro sin resultados | "Limpiar filtros" |
| **First use** | El usuario llega por primera vez al módulo | "Empezar" / tutorial |
| **Error** | Fallo de carga de datos | "Reintentar" |
| **No permission** | Sin acceso al contenido | Contactar soporte |

### Specs

| Propiedad | Valor |
|---|---|
| Ancho máximo del contenido | `400px` centrado |
| Tamaño del ícono | `48px` |
| Color del ícono | `text.disabled` o `theme.primary.soft` |
| Gap ícono → título | `space.4` — 16px |
| Gap título → descripción | `space.2` — 8px |
| Gap descripción → CTA | `space.5` — 20px |
| Tipografía título | `H3` — 20px / 600 |
| Tipografía descripción | `Body small` — 14px / 400, `text.secondary` |

### Reglas do / don't
- **Do:** adaptar el mensaje al contexto específico. "No hay visitas registradas" > "Sin datos".
- **Don't:** mostrar más de un CTA en un empty state.
- **Don't:** usar ilustraciones complejas — íconos simples son suficientes y más mantenibles.

---

## 8.25 File upload — especificación

### Anatomía
```
┌──────────────────────────────────────────┐
│                                          │
│    ⬆   Arrastra archivos aquí           │   ← Dropzone
│        o  haz clic para seleccionar      │
│        PDF, XLSX hasta 10 MB            │
│                                          │
└──────────────────────────────────────────┘

  documento_aprobado.pdf   245 KB   [×]    ← File list item
  reporte_enero.xlsx       1.2 MB   [×]
```

### Estados de la dropzone

| Estado | Visual |
|---|---|
| `default` | Borde `2px dashed border.default`, fondo `surface.default` |
| `hover` | Borde `2px dashed theme.primary`, fondo `theme.primary.soft` |
| `dragover` | Borde `2px solid theme.primary`, fondo `theme.primary.soft` más intenso |
| `loading` | Spinner centrado, borde `theme.primary` |
| `error` | Borde `status.error`, texto de error debajo |

### Specs

| Propiedad | Valor |
|---|---|
| Altura mínima del dropzone | `120px` |
| Border radius | `radius.lg` — 16px |
| Tipografía instrucción | `Body` — 16px |
| Tipografía restricciones | `Body small` — 14px, `text.secondary` |
| Alto de file list item | `44px` |
| Ícono de archivo | `20px` |
| Color nombre de archivo | `text.primary` |
| Color tamaño de archivo | `text.secondary` |

### Reglas do / don't
- **Do:** mostrar el progreso de carga por archivo individual cuando hay múltiples archivos.
- **Do:** validar tipo y tamaño de archivo antes de iniciar la carga.
- **Don't:** bloquear la interfaz completa durante la carga — hacerlo en segundo plano.

---

## 8.26 Topbar / App bar — especificación

### Anatomía — Desktop
```
┌──────────────────────────────────────────────────────┐
│ [Logo] [Nombre del módulo]     [Acciones]  [Avatar]  │  56px
└──────────────────────────────────────────────────────┘
```

### Anatomía — Mobile
```
┌──────────────────────────────────────┐
│ [←]  Título de la vista       [⋮]   │  56px
└──────────────────────────────────────┘
```

### Specs

| Propiedad | Valor |
|---|---|
| Alto | `56px` |
| Padding horizontal | `space.4` (mobile) / `space.6` (desktop) |
| Fondo | `surface.default` |
| Borde inferior | `1px solid border.subtle` |
| Z-index | `z.sticky` — 200 |
| Sombra en scroll | `shadow.sm` (aparece al hacer scroll down) |
| Tipografía título | `H3` o `Body strong` — 16–20px / 600 |

### Reglas do / don't
- **Do:** en mobile, el botón de retroceso es siempre el primer elemento a la izquierda.
- **Don't:** colocar más de 3 acciones en la topbar — el resto va en un Dropdown `⋮`.

---

## 8.27 Side nav — especificación

### Anatomía
```
┌─────────────────────┐
│  [Logo]             │
├─────────────────────┤
│  ○  Dashboard       │  ← ítem inactivo
│  ●  Visitas         │  ← ítem activo
│  ○  Inventario      │
│    ○  Bodegas       │  ← sub-ítem (anidado 1 nivel)
│    ○  Pallets       │
│  ○  Reportes        │
├─────────────────────┤
│  ○  Configuración   │  ← sección secundaria al fondo
│  [Avatar]  Usuario  │
└─────────────────────┘
```

### Specs

| Propiedad | Valor |
|---|---|
| Ancho expandido | `240px` |
| Ancho colapsado (íconos) | `64px` |
| Alto de ítem | `44px` |
| Padding de ítem | `space.4` horizontal |
| Indent de sub-ítem | `space.8` — 32px |
| Fondo ítem activo | `theme.primary.soft` |
| Texto / ícono activo | `theme.primary` |
| Borde izq. ítem activo | `3px solid theme.primary` |
| Fondo hover | `background.subtle` |
| Transición colapso | `width` `300ms` `motion.easing.standard` |

### Reglas do / don't
- **Do:** solo un nivel de sub-ítems. Sub-sub-ítems están prohibidos.
- **Do:** marcar el ítem activo con `aria-current="page"`.
- **Don't:** usar Side nav en mobile — reemplazar con Bottom tab bar o Drawer.

---

## 8.28 Bottom sheet — especificación

### Anatomía
```
   ──────── handle (grip indicator) ────────
   ┌────────────────────────────────────────┐
   │ Título (opcional)                      │
   │                                        │
   │ Contenido libre / Lista de acciones    │
   │                                        │
   │ [Acción principal]                     │
   └────────────────────────────────────────┘
```

### Specs

| Propiedad | Valor |
|---|---|
| Border radius top | `radius.xl` — 20px |
| Fondo | `surface.default` |
| Sombra | `shadow.lg` |
| Z-index (overlay) | `z.overlay` — 300 |
| Z-index (sheet) | `z.modal` — 400 |
| Alto del handle grip | `4px × 32px`, color `border.default`, centrado |
| Padding | `space.5` — 20px |
| Padding top (bajo el grip) | `space.3` — 12px |
| Padding bottom | `safe-area-inset-bottom + space.4` |
| Snap points | `auto height`, `50% viewport`, `90% viewport` |
| Animación entrada | Slide up `300ms` `motion.easing.decelerate` |

### Reglas do / don't
- **Do:** usar Bottom sheet en mobile para acciones contextuales, selección de opciones o detalle rápido.
- **Don't:** usar Bottom sheet en desktop — usar Modal o Dropdown.
- **Don't:** poner formularios complejos en Bottom sheet — mejor pantalla dedicada.

---

## 8.26b Table — especificación completa

> Esta sección contiene la especificación técnica completa del componente Table (tokens, anatomía, estados, snippets). Las reglas de uso en dashboards se mantienen en §8.31.4 como referencia cruzada ligera — no duplicar spec aquí.

### Anatomía completa

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  Título de tabla   N registros   [🔍 Buscar…]  [Filtrar]  [+ Acción CTA]    │ ← Toolbar
│  [Filtro A ×]  [Filtro B ×]                              [Limpiar filtros]  │ ← Filter bar
├──────────────────────────────────────────────────────────────────────────────┤
│  [□] Columna ↓   Columna   Columna   Columna numérica ↑   Acciones          │ ← Header (44px)
├──────────────────────────────────────────────────────────────────────────────┤
│  [■] Finca El Retiro          14/04/2026   ● Aprobado     1,200   [✎][⋮]   │ ← Fila seleccionada
│  [□] Finca La Esperanza       13/04/2026   ● Pendiente      980   [✎][⋮]   │ ← Fila regular
│  [□] Finca Los Pinos          10/04/2026   ● Rechazado    1,450   [✎][⋮]   │
├──────────────────────────────────────────────────────────────────────────────┤
│  Mostrando 1–20 de 348              [←] 1  2  3 … 17  18 [→]               │ ← Footer
└──────────────────────────────────────────────────────────────────────────────┘
```

### Zonas del componente

**Toolbar** — siempre visible, contiene: título + conteo de registros, buscador, botón de filtros, CTA principal. Se reemplaza por la barra de bulk cuando hay filas seleccionadas.

**Filter bar** — aparece solo cuando hay filtros activos. Chips removibles + "Limpiar filtros" a la derecha.

**Barra de bulk actions** — reemplaza al toolbar cuando hay ≥ 1 fila seleccionada. Muestra conteo + acciones masivas (Aprobar, Exportar, Eliminar). El fondo es `theme.primary.soft`, borde inferior `theme.primary`.

**Header** — siempre `44px`, no cambia con la densidad de filas. Fondo `background.subtle`.

**Filas** — altura según densidad (ver tabla de densidades).

**Footer** — conteo de registros visibles + paginación.

### Densidades de fila

| Densidad | Altura | Cuándo usar |
|---|---|---|
| `compact` | `36px` | Mucho volumen de datos, usuarios expertos. Solo desktop. |
| `regular` | `44px` | **Default** — uso estándar |
| `comfortable` | `56px` | Filas con avatar, dos líneas de texto o íconos |

> `compact` nunca se usa en mobile — el touch target mínimo es 44px.

### Tipos de celda

| Tipo | Alineación | Tipografía | Tokens especiales |
|---|---|---|---|
| **Texto** | izquierda | `Body small` 14px / 400 | — |
| **Texto 2 líneas** | izquierda | Línea 1: 14px/500 · Línea 2: 12px/400 `text.secondary` | — |
| **Número** | derecha | 14px / 400 | `font-variant-numeric: tabular-nums` |
| **Fecha** | izquierda | 13px / 400 `text.secondary` | Relativa si < 7 días, `DD/MM/AAAA` si ≥ 7 días |
| **Badge de estado** | izquierda | Ver §8.11 Badge | dot de color + label |
| **Avatar** | izquierda | Ver §8.18 Avatar | 28px en regular / 24px en compact |
| **Código / ID** | izquierda | 12px `font.mono` `text.secondary` | `font-variant-numeric: tabular-nums` |
| **Acciones** | derecha | — | Máx. 2 directas + `⋮` Dropdown; ancho fijo |

### Specs de tokens

| Zona / Propiedad | Valor |
|---|---|
| **Contenedor** border radius | `radius.lg` — 16px |
| **Contenedor** sombra | `shadow.sm` |
| **Contenedor** borde | `1px solid border.subtle` |
| **Toolbar** padding | `space.4` vertical · `space.5` horizontal |
| **Filter bar** padding | `space.2` vertical · `space.5` horizontal |
| **Bulk bar** fondo | `theme.primary.soft` · borde inferior `theme.primary` |
| **Header** alto | `44px` (fijo, no varía con densidad) |
| **Header** fondo | `background.subtle` |
| **Header** borde inferior | `1px solid border.default` |
| **Header** tipografía | `Label` — 12px / 600 · `text.secondary` |
| **Fila compact** alto | `36px` |
| **Fila regular** alto | `44px` |
| **Fila comfortable** alto | `56px` |
| **Fila** padding horizontal | `space.4` — 16px |
| **Fila** separador | `1px solid border.subtle` |
| **Fila** hover fondo | `background.subtle` |
| **Fila seleccionada** fondo | `theme.primary.soft` |
| **Fila seleccionada** borde izq. | `3px solid theme.primary` |
| **Sort icon inactivo** | `↑↓` · `text.disabled` · 14px |
| **Sort icon activo** | `↑` o `↓` · `theme.primary` |
| **Footer** padding | `space.3` vertical · `space.5` horizontal |
| **Paginación** botón | `44×44px` · `radius.sm` · activo: fondo `theme.primary`, texto `theme.onPrimary` |

### Ordenamiento

- Ícono `↑↓` en todas las columnas ordenables, en `text.disabled`.
- Columna activa muestra `↑` o `↓` en `theme.primary`.
- Solo una columna activa a la vez.
- Al hacer clic en una columna activa se invierte la dirección.

### Selección de filas

- Checkbox en la primera columna (20px, touch target 44px).
- Checkbox de header en estado `indeterminate` cuando la selección es parcial.
- Fila seleccionada: fondo `theme.primary.soft` + borde izquierdo `3px solid theme.primary`.
- Al seleccionar ≥ 1 fila el toolbar se reemplaza por la barra de bulk actions.
- La barra de bulk muestra el conteo y las acciones disponibles para múltiples registros.
- Las acciones destructivas masivas siempre requieren Modal de confirmación.

### Filtros

- Filtros activos se muestran como Chips removibles (§8.12) debajo del toolbar.
- Un solo botón "Limpiar filtros" elimina todos a la vez.
- Los filtros persisten en la URL (`?region=sonora&estado=aprobado`) para que el usuario pueda compartir la vista filtrada.

### Columnas

- La columna de acciones siempre va al extremo derecho con ancho fijo.
- Las columnas numéricas usan `text-align: right` + `font-variant-numeric: tabular-nums`.
- Las columnas de fecha reciente (< 7 días) usan formato relativo ("hace 2 días").
- Máximo 2 acciones directas visibles por fila; el resto en Dropdown `⋮`.
- El ancho mínimo de columna de texto es `120px` para evitar truncado excesivo.

### Estados obligatorios

Toda tabla debe tener los tres estados implementados:

| Estado | Composición |
|---|---|
| **Loading** | Skeleton de filas — misma estructura que las filas reales (ver §8.22 Skeleton). El header se mantiene visible. |
| **Empty** | Header visible + Empty state centrado (ícono 40px + título H3 + descripción + CTA). Mensaje específico al contexto: "Sin visitas registradas" > "Sin datos". |
| **Error** | Header visible + ícono advertencia + mensaje humano + botón "Reintentar". Nunca mostrar stack traces. |

### Snippet React (estructura de columnas)

```tsx
interface Column<T> {
  key: keyof T;
  label: string;
  sortable?: boolean;
  type?: 'text' | 'number' | 'date' | 'badge' | 'avatar' | 'mono' | 'actions';
  width?: string;          // ancho fijo (ej: '100px') — solo para acciones
  align?: 'left' | 'right';
  render?: (value: unknown, row: T) => ReactNode;  // celda custom
}

interface TableProps<T> {
  columns: Column<T>[];
  data: T[];
  loading?: boolean;
  error?: string;
  emptyMessage?: string;
  selectable?: boolean;
  onSelectionChange?: (selected: T[]) => void;
  density?: 'compact' | 'regular' | 'comfortable';
  sortKey?: keyof T;
  sortDir?: 'asc' | 'desc';
  onSort?: (key: keyof T) => void;
  pagination?: { page: number; total: number; pageSize: number; onChange: (p: number) => void };
}
```

### Accesibilidad

```tsx
<table role="grid" aria-label="Visitas de campo" aria-rowcount={total}>
  <thead>
    <tr role="row">
      <th role="columnheader" aria-sort="descending">Finca / Visita</th>
      <th role="columnheader" aria-sort="none">Fecha</th>
    </tr>
  </thead>
  <tbody>
    {rows.map((row, i) => (
      <tr role="row" aria-rowindex={i + 1} aria-selected={selected.has(row.id)}>
        <td role="gridcell">{row.name}</td>
      </tr>
    ))}
  </tbody>
</table>
```

- `aria-sort` en cada `<th>` ordenable: `"ascending"`, `"descending"` o `"none"`.
- `aria-selected` en cada `<tr>` seleccionable.
- `aria-rowcount` en `<table>` con el total de registros (no solo los visibles).
- La paginación lleva `role="navigation"` + `aria-label="Paginación"`.
- Navegación por teclado: `Tab` entre controles, `Space` para seleccionar fila, `Enter` para abrir detalle.

### Reglas do / don't

- **Do:** mostrar siempre el header aunque la tabla esté vacía o en error — orienta al usuario sobre qué datos esperaba ver.
- **Do:** usar skeleton de filas (no spinner) para la carga inicial — preserva el contexto visual.
- **Do:** persistir filtros y ordenamiento en la URL — el usuario puede compartir o volver a la misma vista.
- **Do:** confirmar con Modal `sm` cualquier acción destructiva por fila o masiva.
- **Don't:** usar `compact` en mobile — touch target mínimo es 44px.
- **Don't:** mostrar más de 2 acciones directas por fila — el resto en `⋮`.
- **Don't:** paginar cuando hay menos de 20 registros — mostrar todo.
- **Don't:** aplicar scroll horizontal en mobile — colapsar columnas menos importantes o usar vista de lista (§8.28b).

---

## 8.26c Divider — especificación

### Variantes

| Variante | Uso |
|---|---|
| **Horizontal** | Separación entre secciones, grupos de formulario, ítems de lista |
| **Vertical** | Separación inline entre acciones, en topbars o grupos de botones |
| **Con label** | Separador semántico con texto centrado (ej: "O continúa con") |

### Specs

| Propiedad | Valor |
|---|---|
| Grosor | `1px` |
| Color | `border.subtle` |
| Margin vertical (horizontal divider) | `space.4`–`space.6` (16–24px) según contexto |
| Margin horizontal (vertical divider) | `space.3` — 12px |
| Tipografía del label | `Caption` — 12px / 500, `text.secondary` |
| Padding del label | `space.3` a cada lado |

```css
.fk-divider {
  border: none;
  border-top: 1px solid var(--fk-global-border-subtle);
  margin-block: var(--fk-space-4);
}
.fk-divider--vertical {
  border-top: none;
  border-left: 1px solid var(--fk-global-border-subtle);
  align-self: stretch;
  margin-inline: var(--fk-space-3);
}
.fk-divider--label {
  display: flex; align-items: center; gap: var(--fk-space-3);
}
.fk-divider--label::before,
.fk-divider--label::after {
  content: ''; flex: 1;
  border-top: 1px solid var(--fk-global-border-subtle);
}
```

---

## 8.26d Date picker — especificación

### Anatomía

```
┌─────────────────────────────────────────────┐
│  Fecha inicio              Fecha fin         │  ← inputs con ícono de calendario
└─────────────────────────────────────────────┘

         ┌──────── Abril 2026 ────────┐
         │  [←]                  [→]  │
         │  Lu  Ma  Mi  Ju  Vi  Sa  Do│
         │                    1   2  3│
         │   6   7   8   9  10  11 12│
         │  13  14● 15  16  17  18 19│   ← día seleccionado
         │  20  21  22  23  24  25 26│
         │  27  28  29  30           │
         └───────────────────────────┘
```

### Specs

| Propiedad | Valor |
|---|---|
| Input trigger | Mismo estilo que Input (sección 8.5), ícono de calendario trailing |
| Panel fondo | `surface.elevated` |
| Panel sombra | `shadow.lg` |
| Panel border radius | `radius.lg` — 16px |
| Z-index del panel | `z.dropdown` — 100 |
| Alto de celda de día (desktop/tablet) | `36px` |
| Alto de celda de día (mobile) | `44px` — cumplir touch target mínimo (`control.md`) |
| Ancho de celda de día (desktop/tablet) | `36px` |
| Ancho de celda de día (mobile) | `44px` |
| Día seleccionado | Fondo `theme.primary`, texto `theme.onPrimary`, `radius.full` |
| Día hover | Fondo `theme.primary.soft`, texto `theme.primary`, `radius.full` |
| Día de hoy (sin seleccionar) | Borde `1px solid theme.primary`, texto `theme.primary` |
| Día deshabilitado | Texto `text.disabled`, no interactivo |
| Rango entre fechas | Fondo `theme.primary.soft` en celdas intermedias |
| Tipografía de día | `Label` — 14px / 600 |
| Tipografía de cabecera (Lu, Ma...) | `Caption` — 12px / 500, `text.secondary` |
| Animación de apertura | `opacity + translateY(-4px→0)` `200ms` `motion.easing.decelerate` |

### Variantes

| Variante | Descripción |
|---|---|
| **Single date** | Selección de una sola fecha |
| **Date range** | Fecha inicio + fecha fin con rango resaltado |
| **Month picker** | Solo mes y año, sin días |

### Reglas do / don't
- **Do:** en mobile, abrir el date picker como Bottom Sheet, no como panel flotante. Las celdas de día deben ser `44×44px` en mobile para cumplir el touch target mínimo.
- **Do:** en iOS / Android nativos, usar el date picker del sistema para garantizar accesibilidad y touch targets sin esfuerzo adicional.
- **Do:** mostrar el formato esperado en el placeholder del input: "DD/MM/AAAA".
- **Don't:** bloquear el teclado nativo en mobile — en iOS/Android nativos, usar el date picker del sistema.

---

## 8.28b List / List item — especificación

El List es el componente base para mostrar colecciones de ítems en vistas móviles y web. Reemplaza el patrón de mapear arrays sobre `<div>` ad hoc — estandariza alturas, estados, densidades y composición de elementos leading/trailing.

### Anatomía de un ítem

```
┌──────────────────────────────────────────────────────┐
│ [leading?]  [título]                  [trailing?]    │  ← min-height según densidad
│             [subtítulo?]                             │
└──────────────────────────────────────────────────────┘
     ↑               ↑                       ↑
  Avatar /       content area            Badge / meta /
  Icon box /     (flex: 1)               chevron / dot
  Checkbox /
  Dot
```

Todas las partes son opcionales excepto el título. El ítem se compone de izquierda a derecha: leading → content → trailing, con `gap: space.3` entre cada zona.

### Densidades

| Densidad | Altura mínima | Cuándo usar |
|---|---|---|
| `compact` | `control.sm` — 36px | Listas densas en desktop, paneles de filtro |
| `regular` | `control.md` — 44px | **Default** — uso estándar en web y mobile |
| `comfortable` | `control.lg` — 52px | Ítems con imagen, avatar grande, o dos líneas amplias |

> En mobile (`< md`) no usar `compact` — el touch target mínimo es 44px.

### Variantes de contenedor

| Variante | Descripción | Cuándo usar |
|---|---|---|
| **Bordered** | Fondo `surface.default` + borde + `shadow.sm` | Default para listas standalone |
| **Flush** | Sin fondo ni borde — hereda el contenedor padre | Dentro de cards o Bottom Sheets |

### Elementos leading

| Elemento | Tamaño regular | Tamaño compact | Uso |
|---|---|---|---|
| Avatar (imagen / iniciales) | `40px` circular | `32px` | Personas, usuarios, inspectores |
| Icon box | `40px` `radius.sm` | `32px` | Documentos, estados, categorías |
| Checkbox | `20px` (touch target 44px) | `20px` | Selección múltiple de ítems |
| Dot de estado | `8px` circular | `8px` | Estado rápido sin texto |
| Ninguno | — | — | Listas simples de texto |

Los colores del Icon box siguen los tokens semánticos: `theme.primary.soft` / `status.success.soft` / `status.warning.soft` / `status.error.soft`.

### Elementos trailing

| Elemento | Cuándo usar |
|---|---|
| Badge de estado | Estado del ítem (Aprobado / Pendiente / Rechazado) |
| Meta texto | Fecha relativa, peso, cantidad — `Caption` `text.secondary` |
| Chevron right (`›`) | Indica navegación a detalle — siempre en `text.disabled` |
| Dot de estado | Estado rápido (success / warning / error) |
| Ícono de acción | Máximo 1 acción directa visible; resto en Dropdown `⋮` |

### Estados del ítem

| Estado | Visual |
|---|---|
| `default` | Fondo transparente, sin borde izquierdo |
| `hover` | Fondo `background.subtle` |
| `active` (pressed) | Fondo `theme.primary.soft` |
| `selected` | Fondo `theme.primary.soft` + borde izquierdo `3px solid theme.primary` + título en `theme.primary` / 600 |
| `disabled` | `opacity: 0.4`, `cursor: not-allowed`, no interactivo |
| `focus-visible` | `outline: 2px solid border.focus`, `outline-offset: -2px` |

### Specs técnicas

| Propiedad | Valor |
|---|---|
| Padding horizontal | `space.4` — 16px |
| Padding vertical (comfortable) | `space.3` — 12px |
| Gap entre zonas (leading/content/trailing) | `space.3` — 12px |
| Separador entre ítems | `1px solid border.subtle` |
| Tipografía título | `Body small` — 14px / 500, `text.primary` |
| Tipografía subtítulo | `Caption` — 12px / 400, `text.secondary` |
| Tipografía meta trailing | `Caption` — 12px / 400, `text.secondary` |
| Tipografía section header | `Overline` — 11px / 600, `text.secondary`, fondo `background.subtle` |
| Transición hover | `background-color` `120ms` `motion.easing.standard` |

### Section headers (agrupación)

Cuando la lista tiene secciones, cada grupo va precedido de un header con el rol tipográfico `Overline` sobre fondo `background.subtle`:

```
┌─────────────────────────────────┐
│  HOY                            │  ← section header (Overline)
├─────────────────────────────────┤
│  ítem                           │
│  ítem                           │
├─────────────────────────────────┤
│  AYER                           │  ← section header
├─────────────────────────────────┤
│  ítem                           │
└─────────────────────────────────┘
```

### Estado de carga (skeleton)

El skeleton replica exactamente la estructura del ítem real — mismo leading, mismas proporciones de título y subtítulo. Usar `border.subtle` como color base pulsante (ver §8.22 Skeleton loader).

```
┌──────────────────────────────────────────┐
│  [●●●●] ████████████████   [▓▓▓▓▓▓]     │  ← avatar sk + título 65% + badge sk
│         ███████████                      │  ← subtítulo 45%
└──────────────────────────────────────────┘
```

### Estado vacío

Cuando la lista no tiene ítems, mostrar el patrón Empty state (§8.24) dentro del contenedor — el mismo borde/fondo del list se mantiene visible.

### Accesibilidad

- El contenedor raíz usa `role="list"`.
- Cada ítem interactivo es un `<button>` o `<a>` con `role="listitem"`.
- Ítems no interactivos (solo informativos) usan `<div role="listitem">`.
- Los ítems con checkbox usan `role="option"` dentro de un `role="listbox"` cuando es selección múltiple.
- El estado seleccionado se comunica con `aria-selected="true"`.

```tsx
<ul role="list" className="fk-list fk-list--bordered">
  {items.map(item => (
    <li key={item.id} role="listitem" className="fk-list-item fk-list-item--interactive"
        aria-selected={selected === item.id}
        onClick={() => setSelected(item.id)}
        tabIndex={0}
    >
      <div className="fk-list-item__leading">{/* avatar / icon */}</div>
      <div className="fk-list-item__content">
        <span className="fk-list-item__title">{item.title}</span>
        <span className="fk-list-item__subtitle">{item.subtitle}</span>
      </div>
      <div className="fk-list-item__trailing">{/* badge / meta / chevron */}</div>
    </li>
  ))}
</ul>
```

### Snippet React Native

```tsx
import { FlatList, Pressable, View, Text } from 'react-native';
import { useTheme } from '@/theme/ThemeContext';

// En React Native el List se implementa SIEMPRE con FlatList o SectionList.
// Nunca con ScrollView + map — causa problemas de rendimiento en listas largas.

export function FKList<T>({ data, renderItem, keyExtractor, sections }: FKListProps<T>) {
  // Para listas agrupadas usar SectionList en lugar de FlatList
  return (
    <FlatList
      data={data}
      keyExtractor={keyExtractor}
      renderItem={renderItem}
      ItemSeparatorComponent={() => (
        <View style={{ height: 1, backgroundColor: base.color.border.subtle }} />
      )}
    />
  );
}

// List item
export function FKListItem({ title, subtitle, leading, trailing, onPress, selected }: FKListItemProps) {
  const { theme, base } = useTheme();
  return (
    <Pressable
      onPress={onPress}
      style={({ pressed }) => ({
        flexDirection: 'row', alignItems: 'center',
        minHeight: base.control.md,           // 44px
        paddingHorizontal: base.space[4],     // 16px
        gap: base.space[3],                   // 12px
        backgroundColor: selected
          ? theme.primarySoft
          : pressed ? base.color.background.subtle : 'transparent',
        borderLeftWidth: selected ? 3 : 0,
        borderLeftColor: theme.primary,
      })}
      accessibilityRole="button"
      accessibilityState={{ selected }}
    >
      {leading && <View style={{ flexShrink: 0 }}>{leading}</View>}
      <View style={{ flex: 1, minWidth: 0 }}>
        <Text style={{ fontSize: 14, fontWeight: '500', color: selected ? theme.primary : base.color.text.primary }}
          numberOfLines={1}>{title}</Text>
        {subtitle && (
          <Text style={{ fontSize: 12, color: base.color.text.secondary, marginTop: 1 }}
            numberOfLines={1}>{subtitle}</Text>
        )}
      </View>
      {trailing && <View style={{ flexShrink: 0 }}>{trailing}</View>}
    </Pressable>
  );
}
```

### Reglas do / don't

- **Do:** usar `FlatList` / `SectionList` en React Native — nunca `ScrollView` con `map`.
- **Do:** en listas navegables, incluir siempre el chevron trailing para indicar que hay un detalle.
- **Do:** replicar en el skeleton el mismo número de líneas y proporciones del ítem real.
- **Do:** en listas con section headers, usar `SectionList` en RN y `role="group"` con `aria-label` en web.
- **Don't:** poner más de 2 acciones directas visibles en el trailing de un ítem — el resto en Dropdown `⋮`.
- **Don't:** usar `compact` en mobile — el touch target mínimo es 44px.
- **Don't:** anidar listas interactivas dentro de otras listas interactivas.
- **Don't:** mezclar ítems interactivos y no interactivos en la misma lista sin diferenciación visual clara.

---

## 8.29 Patrones de navegación

La navegación es la estructura que conecta vistas. El patrón correcto depende de tres factores: plataforma, número de secciones principales y profundidad del flujo.

### Árbol de decisión

```
¿Es mobile nativo (React Native)?
  └─ Sí → ¿Cuántas secciones principales?
            ├─ 2–5 → Bottom Tab Bar
            └─ 6+  → Drawer + Bottom Tab Bar (tabs para las 4 más usadas)

¿Es web / Angular / Next.js?
  └─ ¿Ancho de pantalla?
      ├─ < lg (< 1024px) → Topbar + Drawer (hamburger)
      └─ ≥ lg            → Side Nav + Topbar
```

### 8.29.1 Bottom Tab Bar — React Native

Usar para apps donde el usuario alterna frecuentemente entre secciones sin jerarquía padre-hijo.

**Estructura:**
```
[  Dashboard  ][  Visitas  ][  Inventario  ][  Perfil  ]
     ●                                                      ← indicador activo
```

| Propiedad | Valor |
|---|---|
| Número de tabs | 2–5 (máximo). Con 6+ añadir "Más" al final |
| Alto del tab bar | `56px` + `safe-area-inset-bottom` |
| Tamaño del ícono | `24px` |
| Tipografía label | `Caption` — 11px / 500 |
| Gap ícono → label | `space.1` — 4px |
| Tab activo | ícono + label en `theme.primary` |
| Tab inactivo | ícono + label en `text.disabled` |
| Fondo | `surface.default` + borde superior `border.subtle` |
| Badge de notificación | Badge dot `8px` en esquina superior derecha del ícono |

**Reglas:**
- El tab activo nunca navega a otra pantalla — hace scroll al top o refresca.
- Nunca incluir tabs de acciones destructivas (eliminar, cerrar sesión).
- El primer tab es siempre el más importante (Dashboard / Home).

**Snippet React Navigation:**
```typescript
<Tab.Navigator
  screenOptions={{
    tabBarActiveTintColor: theme.primary,
    tabBarInactiveTintColor: base.color.text.disabled,
    tabBarStyle: {
      height: 56 + insets.bottom,
      paddingBottom: insets.bottom,
      borderTopColor: base.color.border.subtle,
      backgroundColor: base.color.surface.default,
    },
    tabBarLabelStyle: { fontSize: 11, fontWeight: '500' },
  }}
>
  <Tab.Screen name="Dashboard" component={DashboardScreen} />
  <Tab.Screen name="Visitas"   component={VisitasScreen}   />
</Tab.Navigator>
```

### 8.29.2 Stack Navigator — React Native

Usar para flujos lineales: lista → detalle → edición.

```
[Lista de visitas]  →  [Detalle de visita]  →  [Editar visita]
      ↑ pop                  ↑ pop
```

**Reglas:**
- Profundidad máxima: **4 niveles**. Más profundidad indica que se necesita refactorizar el flujo.
- El botón de retroceso (`←`) es siempre visible en pantallas de nivel 2+.
- Nunca ocultar el botón de retroceso para "forzar" un flujo — usar Modal o Bottom Sheet en su lugar.
- Las acciones de creación/edición van en Modal, no en el Stack, para no romper el historial.

**Transición:** `slide_from_right` en Android; `default` (card) en iOS. No personalizar a menos que la UX lo exija.

### 8.29.3 Drawer — React Native (complemento)

Usar cuando el número de secciones supera 5 o cuando hay secciones secundarias de baja frecuencia.

```
┌──────────────────┬─────────────────────────────┐
│  [Logo]          │                             │
│  ── Principal ── │    Contenido de la app      │
│  Dashboard       │                             │
│  Visitas       ● │                             │
│  Inventario      │                             │
│  ── Secundario── │                             │
│  Configuración   │                             │
│  Ayuda           │                             │
│                  │                             │
│  [Avatar] Nombre │                             │
└──────────────────┴─────────────────────────────┘
```

**Specs:**
- Ancho del drawer: `280px` o `85%` del viewport, lo que sea menor.
- Overlay: `surface.overlay`.
- Cierre: swipe izquierda, tap en overlay, botón `×`.
- Animación: slide from left `300ms` `motion.easing.decelerate`.

### 8.29.4 Side Nav — Web (desktop ≥ lg)

Ver especificación completa en **8.27 Side nav**. Reglas de composición:

```
┌──────────────────────────────────────────────────────────┐
│                      Topbar (56px)                       │
├──────────────┬───────────────────────────────────────────┤
│              │                                           │
│  Side Nav    │          Área de contenido                │
│  (240px)     │          (container con max-width)        │
│              │                                           │
└──────────────┴───────────────────────────────────────────┘
```

- El Side Nav es `position: fixed` o `sticky`, no desplaza al contenido.
- El área de contenido recibe un `margin-left: 240px` (o `64px` cuando está colapsado).
- La Topbar ocupa `100vw` encima de ambas columnas.

### 8.29.5 Topbar + Drawer — Web (mobile/tablet < lg)

En breakpoints menores a `lg`, el Side Nav se reemplaza por:

1. **Topbar** con botón hamburger `☰` a la izquierda.
2. **Drawer** que se abre desde la izquierda sobre el contenido (overlay).

```
┌────────────────────────────────────────┐
│  ☰  [Logo]            [Avatar]  [⋮]   │  Topbar
├────────────────────────────────────────┤
│                                        │
│          Contenido (full width)        │
│                                        │
└────────────────────────────────────────┘
```

### 8.29.6 Reglas de profundidad de navegación

| Plataforma | Profundidad máxima | Cómo manejar más niveles |
|---|---|---|
| React Native (Stack) | 4 niveles | Modal o nuevo flujo desde cero |
| Web (rutas) | 4 segmentos de URL | Tabs dentro de la vista, no más rutas |
| Modales anidados | 1 nivel | Prohibido anidar modales |
| Side nav sub-ítems | 1 nivel de anidamiento | Sub-sub-ítems no permitidos |

---

## 8.30 Patrones de estado de pantalla

Toda vista puede estar en uno de los siguientes estados. Cada uno tiene una composición visual definida. Nunca mezclar estados simultáneamente en la misma región de la pantalla.

### Diagrama de estados de una vista

```
           [Error de red]
                ↕
[Cargando] → [Con datos] → [Sin datos / vacío]
                ↕
           [Error de servidor]
```

### 8.30.1 Estado de carga — Loading

**Cuándo usar cada patrón:**

> Ver especificación completa del Spinner en **§8.22b — Spinner / Loading indicator**.

| Situación | Patrón | Razón |
|---|---|---|
| Carga inicial de una vista con estructura conocida | **Skeleton** | El usuario ve la estructura antes que el contenido |
| Operación breve (`< 500ms`) sin estructura conocida | **Spinner centrado en área** | La pantalla no se "desmonta" |
| Carga de página completa / primera vez | **Skeleton de página** | Evita flash de contenido vacío |
| Acción de botón (submit, guardar) | **Spinner en el botón** (`variant="white"` o `"primary"`) | No bloquear el resto de la UI |
| Búsqueda async / validación de campo | **Spinner trailing en input** | La estructura del resultado no se conoce aún |
| Re-carga de sección con contenido existente | **Overlay spinner** sobre el área | Preserva el layout, no colapsa la vista |
| Carga en background (datos secundarios) | **Spinner `muted` inline** en el área afectada | No interrumpir el flujo principal |

**Composición del Skeleton de vista:**

```
┌─────────────────────────────────────────┐
│  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓     ▓▓▓▓▓▓▓▓          │  ← KPI skeletons
│  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓     ▓▓▓▓▓▓▓▓          │
├─────────────────────────────────────────┤
│  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  │  ← tabla skeleton
│  ▓▓▓▓▓▓ ▓▓▓▓▓▓▓▓▓▓▓▓ ▓▓▓▓▓▓▓▓▓▓▓▓▓  │
│  ▓▓▓▓▓▓ ▓▓▓▓▓▓▓▓▓▓▓▓ ▓▓▓▓▓▓▓▓▓▓▓▓▓  │
└─────────────────────────────────────────┘
```

**Transición loading → contenido:** `opacity: 0 → 1` en `200ms` `motion.easing.decelerate`. El Skeleton nunca desaparece bruscamente.

**Reglas:**
- Nunca mostrar datos parciales mientras otra parte de la vista carga — esperar o usar regiones independientes.
- Si la carga supera `8 segundos`, mostrar mensaje de "Esto está tardando más de lo esperado" con opción de reintentar.
- El Spinner de botón no puede estar activo por más de `30 segundos` sin feedback al usuario.

### 8.30.2 Estado vacío — Empty state

Ver composición completa en **8.24**. Reglas de uso contextual:

**Empty state en tabla:**
```
┌───────────────────────────────────────────────────┐
│  Nombre ↑   Fecha        Estado      Acciones     │  ← header de tabla visible
├───────────────────────────────────────────────────┤
│                                                   │
│              📋                                   │
│        No hay registros aún                       │
│     Crea el primero desde el botón superior       │
│                                                   │
└───────────────────────────────────────────────────┘
```
El header de la tabla **se mantiene visible** en el empty state — ayuda al usuario a entender qué tipo de datos irán ahí.

**Empty state en búsqueda:**
```
              🔍
        Sin resultados para "mango"
   Intenta con otro término o limpia los filtros
              [Limpiar búsqueda]
```
Siempre mostrar el término de búsqueda en el mensaje. Siempre ofrecer una acción de escape.

### 8.30.3 Estado de error — tipos y composición

#### Error de red / sin conexión

```
              📡
        Sin conexión a internet
   Verifica tu conexión y vuelve a intentarlo

              [Reintentar]
```

| Propiedad | Valor |
|---|---|
| Ícono | `48px`, color `text.disabled` |
| Título | `H3`, mensaje humano (no código de error) |
| Descripción | `Body small`, `text.secondary` |
| CTA | Botón primario "Reintentar" |
| Auto-retry | Sí — reintentar automáticamente cuando vuelve la conexión |

#### Error de servidor (5xx)

```
              ⚠
        Algo salió mal
   Hubo un problema al cargar esta información.
   Nuestro equipo ya fue notificado.

        [Reintentar]    [Ir al inicio]
```

- Nunca mostrar stack traces o mensajes técnicos al usuario.
- Siempre incluir "Reintentar" + una salida alternativa.
- Registrar el error silenciosamente (logging/analytics).

#### Error de permisos (403)

```
              🔒
        Acceso restringido
   No tienes permiso para ver este contenido.
   Contacta a tu administrador si crees que es un error.
```

- No ofrecer "Reintentar" — el problema no se resolverá reintentando.
- Sí ofrecer "Ir al inicio" o "Contactar soporte".

#### Error de validación en formulario

No es un estado de pantalla sino un estado de componente. Ver reglas en **8.5 Input** y **8.2 Reglas de formularios**.

**Resumen de colores por tipo de error:**

| Tipo | Color principal | Ícono sugerido |
|---|---|---|
| Sin conexión | `text.disabled` | señal / wifi off |
| Error servidor | `status.warning` | triángulo advertencia |
| Error permisos | `text.disabled` | candado |
| Error validación | `status.error` | círculo × |
| Sin resultados | `text.disabled` | lupa |
| Sin datos | `text.disabled` | documento vacío |

### 8.30.4 Estado de éxito — post-acción

El éxito de una acción se comunica de **menor a mayor peso** según la criticidad:

| Nivel | Cuándo | Patrón |
|---|---|---|
| **Micro** | Guardado auto, toggle activado | Toast `success` auto-dismiss `3s` |
| **Acción completada** | Formulario enviado, ítem creado | Toast `success` + actualización inmediata de la lista |
| **Flujo completado** | Multi-step form terminado, proceso aprobado | Pantalla de confirmación dedicada |
| **Proceso crítico** | Aprobación de documento, envío de reporte | Pantalla de confirmación + email de notificación |

**Pantalla de confirmación (flujo completado):**
```
            ✓  (ícono animado en theme.primary o status.success)

       ¡Visita registrada exitosamente!

   La visita del 14 de abril ha sido guardada.
   Recibirás una confirmación en tu correo.

        [Ver detalle]    [Nueva visita]
```

La animación del ícono de check: `scale 0→1` con `motion.easing.spring` en `400ms`. Solo una vez, nunca loop.

### 8.30.5 Onboarding / First-use

Usar cuando el usuario accede a un módulo por primera vez y necesita contexto para entender qué hacer.

**Variantes:**

| Variante | Cuándo usar |
|---|---|
| **Empty state con guía** | El módulo está vacío y la acción es obvia. Ver 8.24. |
| **Tooltip tour** | El módulo tiene datos de ejemplo y quieres señalar los elementos clave (máx. 5 pasos). |
| **Pantalla de bienvenida** | Flujo crítico de onboarding (primer login, configuración inicial). |

**Pantalla de bienvenida:**
```
    [Ilustración o ícono grande del módulo]

    Bienvenido a Gestión de Visitas

    Registra, da seguimiento y analiza las visitas
    a campo de todo tu equipo.

          [Empezar]        [Ver tutorial]
```

**Reglas:**
- El onboarding no debe bloquear el acceso al módulo — siempre debe poder saltarse.
- Máximo 3 pantallas de onboarding (o 5 pasos de tooltip tour).
- No repetir el onboarding al usuario que ya lo completó (persistir estado).
- El "Ver tutorial" puede ser un video corto (`< 2 min`) o una guía en PDF — nunca un wall of text.

---

### 8.30.6 Conectividad persistente y datos offline-first (v2.1)

§8.30.3 cubre el error de red **puntual** (una pantalla que falla al cargar). Este patrón cubre el
caso distinto de una app de campo que ya tiene datos en pantalla y **pierde la conexión mientras se
usa** — no debe romperse ni vaciarse, debe seguir mostrando lo último conocido y avisar que está
desactualizado. Implementado como referencia en `fe-GrowersApp-react/src/shared/network/` y
`src/shared/cache/httpCache.ts`; es contrato de UX multiplataforma, no código específico de RN —
cualquier app de campo (incluyendo Angular en modo kiosco/planta) puede necesitarlo.

**Las 3 piezas del patrón:**

| Pieza | Qué hace | Dónde vive |
|---|---|---|
| **Estado global de conectividad** | Store único (`isOnline`, `syncStatus`, `lastUpdatedAt`) que cualquier pantalla puede leer sin prop-drilling | `connectivityStore` |
| **Toast de conectividad** | Aviso persistente (no se autodescarta) mientras `isOnline === false`; desaparece solo al recuperar conexión | `ConnectivityToast` |
| **Sello "Actualizado hace X"** | Línea discreta por pantalla que muestra cuándo llegó el último dato fresco del servidor, con ícono de advertencia si está offline | `LastUpdated` |

```
┌─────────────────────────────────────┐
│  ⚠ Sin conexión                    │  ← toast persistente, no se autodescarta
├─────────────────────────────────────┤
│  Recepciones                        │
│                                     │
│  🕐 Actualizado hace 12 min         │  ← LastUpdated — ícono normal si online
│  (☁️✕ si está offline, mismo texto) │
│                                     │
│  [... lista con los últimos datos  │  ← nunca se vacía por perder conexión
│       conocidos, no un error ...]  │
└─────────────────────────────────────┘
```

**Caché offline-first con revalidación por TTL:**

- Toda lectura de red pasa por una función de caché (`cachedFetch(key, fetcher, ttlMs)`) que:
  1. Si hay conexión y el dato cacheado sigue "fresco" (dentro del TTL, default 60s) → devuelve el
     caché sin llamar a la red — evita gastar datos móviles en campo por navegación normal (ir y
     volver de un detalle).
  2. Si hay conexión y el dato expiró → llama a la red; si la llamada falla, cae al último caché
     disponible en vez de romper la pantalla.
  3. Si no hay conexión → devuelve directamente el caché; si nunca hubo caché, ahí sí se muestra el
     error de red de §8.30.3.
- Un **bypass manual** (`force: true`) existe para pull-to-refresh — el usuario puede pedir
  explícitamente saltarse el TTL y revalidar contra el servidor.
- El caché sobrevive actualizaciones de la app: el formato de entrada es tolerante a versiones
  anteriores del dato guardado (se trata como "no fresco" en vez de perderse).

**Reglas:**
- El toast de conectividad nunca bloquea la interacción — es informativo, no un modal.
- `lastUpdatedAt` se actualiza únicamente con una respuesta exitosa del servidor, nunca con datos de caché.
- Nunca mostrar una lista vacía solo porque se perdió la conexión — mostrar lo último cacheado + el aviso.

---

## 8.31 Patrones de datos y visualización

### 8.31.1 Paleta de colores para gráficas

Las gráficas no usan el color temático directamente como serie de datos. Usan una paleta independiente, derivada de los 7 temas, diseñada para accesibilidad y distinción entre series.

#### Paleta base (series de datos — tema independiente)

```
Serie 1:  #296199   (Azul arándano)
Serie 2:  #607B32   (Verde espárrago — v2 corregido WCAG)
Serie 3:  #D97706   (Ámbar / warning)
Serie 4:  #BD4264   (Rosa frambuesa — v2 corregido WCAG)
Serie 5:  #68407B   (Morado higo)
Serie 6:  #51583C   (Oliva aguacate)
Serie 7:  #6B7280   (Neutro gris)
```

Esta paleta funciona sobre fondo claro y oscuro. El orden es fijo: siempre asignar la Serie 1 a la métrica más importante.

#### Variantes soft (áreas, barras de baja densidad)

```
Serie 1 soft:  #EEF4F8
Serie 2 soft:  #F6F9EE
Serie 3 soft:  #FFFBEB
Serie 4 soft:  #FBEFF3
Serie 5 soft:  #F4EEF7
Serie 6 soft:  #F7F8F1
Serie 7 soft:  #F3F4F6
```

#### Accesibilidad de colores en gráficas
- Nunca confiar solo en color para distinguir series — usar también: patrones de línea, marcadores de punto distintos, etiquetas directas.
- Contraste entre series adyacentes debe ser distinguible para deuteranopía (rojo-verde). Evitar usar Serie 2 (verde) y Serie 1 (azul) como las dos únicas series sin refuerzo visual adicional.
- Siempre incluir leyenda o etiquetas directas en la gráfica.

### 8.31.1b Escalas de dominio agro — calidad e inocuidad (v2.1)

Además de la paleta categórica de §8.31.1 (series sin orden semántico), el negocio agro de
Freshkampo usa dos escalas **ordinales** — de mejor a peor / de menor a mayor severidad — que se
repiten en dashboards de calidad e inocuidad entre proyectos. Se promueven aquí como tokens de
dominio oficiales (antes solo existían embebidas en el código de un proyecto, sin estandarizar).
Igual que la paleta categórica, son **fijas: no cambian entre temas ni entre modo claro/oscuro** —
tienen valor semántico de dato, no de marca.

#### Escala de calidad de fruta (5 grados)

Grados tal como los maneja el departamento de calidad — de mejor a peor:

```
1+   #3D9A00   (verde — calidad óptima)
1    #86C232   (verde-lima)
2    #D97706   (ámbar)
3    #CA4030   (rojo)
4    #8C2A1F   (rojo oscuro — calidad más baja)
```

#### Escala de severidad (inocuidad / checklists)

Escala continua por umbral mínimo, de menor a mayor peso — para clasificar hallazgos o secciones de
un checklist según severidad (ej. checklist de inocuidad):

| Umbral mínimo | Color |
|---|---|
| `>= 50` | `#D32F2F` |
| `>= 30` | `#E64A19` |
| `>= 10` | `#F57C00` |
| `>= 5` | `#F9A825` |
| `>= 0` | `#558B2F` |

Al aplicar la escala, recorrer los umbrales de mayor a menor y usar el primer color cuyo mínimo el
valor cumple (un valor de `35` cae en el umbral `>= 30`, no en `>= 10`).

**Reglas:**
- Nunca reemplazar estos colores por los tokens de marca (`theme.*`) ni por el semáforo base (`status.*`) — son una escala de datos independiente, igual que la paleta de §8.31.1.
- Ambas escalas se combinan con texto/ícono (nunca solo color) siguiendo la regla general de accesibilidad de §11.
- Un proyecto que necesite una escala ordinal de dominio adicional (ej. riesgo, prioridad) sigue este mismo patrón — colores fijos, independientes del tema, documentados aquí antes de implementarse en más de un proyecto (ver proceso RFC, §12.2).

### 8.31.2 Tipo de gráfica por caso de uso

| Pregunta que responde | Tipo de gráfica | Cuándo NO usarlo |
|---|---|---|
| ¿Cómo evoluciona X en el tiempo? | **Line chart** | Con menos de 3 puntos de datos |
| ¿Cómo se compara X entre categorías? | **Bar chart (vertical)** | Con más de 10 categorías |
| ¿Qué proporción tiene cada parte? | **Donut chart** | Con más de 5 segmentos |
| ¿Cómo se distribuye X a lo largo del tiempo? | **Area chart** | No apilado si las series se superponen mucho |
| ¿Cuántas unidades hay por categoría? | **Bar chart (horizontal)** | Preferir vertical si las etiquetas son cortas |
| ¿Existe correlación entre X e Y? | **Scatter plot** | Audiencias no técnicas sin contexto |
| ¿Cómo se distribuye el progreso de múltiples ítems? | **Horizontal stacked bar** | Con más de 4 segmentos por barra |
| ¿Cuál es el valor puntual de KPIs? | **KPI card (número + delta)** | No usar gráfica cuando un número es suficiente |

**Regla general:** si la gráfica requiere más de `30 segundos` para ser comprendida, reemplazar con una tabla o un KPI card.

### 8.31.3 Anatomía de KPI Card

```
┌────────────────────────────────────┐
│  VISITAS ESTA SEMANA               │  ← Overline / Caption, text.secondary
│                                    │
│  1,284                ↑ 12.4%      │  ← H1 tabular-nums + Badge delta
│                                    │
│  vs. semana anterior               │  ← Body small, text.secondary
└────────────────────────────────────┘
```

**Specs del delta badge:**

| Valor | Color | Ícono | Fondo |
|---|---|---|---|
| Positivo (`↑ 12.4%`) | `status.success` | `↑` | `status.success.soft` |
| Negativo (`↓ 3.1%`) | `status.error` | `↓` | `status.error.soft` |
| Neutro (`→ 0%`) | `text.secondary` | `→` | `border.subtle` |

> El signo del delta es semántico: `↑` es positivo solo si el KPI debe crecer (visitas, ventas). Para KPIs donde bajar es bueno (rechazos, errores), invertir los colores.

**Reglas:**
- El valor principal usa siempre `font-variant-numeric: tabular-nums`.
- Formatear valores grandes con separador de miles: `1,284` no `1284`.
- Mostrar la unidad junto al valor si no es obvia: `$`, `kg`, `ha`, `%`.
- No mostrar más de 4 KPI cards en la misma fila (desktop). En mobile: 2 por fila máximo.

### 8.31.4 Tablas de datos

> La especificación completa de tablas (anatomía, zonas, tipos de celda, densidades, estados, snippets y accesibilidad) está en **§8.26b — Table**. Esta sección recoge solo las reglas de uso en el contexto de dashboards y visualización de datos.

**Reglas de uso en dashboards:**
- Las tablas en dashboards son utilitarias — no promocionales. Sin colores de fondo temáticos en las celdas.
- Los valores numéricos en tablas de datos usan siempre `font-variant-numeric: tabular-nums` y alineación a la derecha.
- Las columnas de fecha reciente (< 7 días) usan formato relativo (`hace 2 días`). Las demás usan `DD/MM/AAAA`.
- Combinar tabla + filtros activos (chips) + buscador es el patrón estándar para vistas de listado.
- En dashboards con KPIs + tabla en la misma vista, la tabla va siempre debajo de los KPIs y ocupa el ancho completo (12 cols).

### 8.31.5 Gráficas agro — patrones específicos

Patrones recurrentes en el contexto de Freshkampo:

| Caso | Gráfica recomendada | Notas |
|---|---|---|
| Visitas por semana / mes | Line chart + área soft | Serie 1 (arándano). Resaltar meta con línea punteada. |
| Producción por finca | Bar chart horizontal | Ordenar de mayor a menor. Etiquetas en kg o ton. |
| Distribución por estado (aprobado/pendiente/rechazado) | Donut chart | 3 segmentos: success / warning / error colors. |
| Comparativa de temporadas | Grouped bar chart | Serie actual vs anterior. |
| Avance de cosecha vs meta | Progress bar prominente + % | `shadow.sm`, color `theme.primary`, meta en línea punteada. |
| Trazabilidad de lotes en tiempo | Timeline horizontal | Ver §8.31.6 — componente Timeline. |
| Inventario por bodega | Stacked horizontal bar | Máx. 4 categorías. Usar paleta base completa. |

---

### 8.31.6 Timeline — especificación

El Timeline visualiza secuencias de eventos ordenados cronológicamente. En Freshkampo se usa principalmente para trazabilidad de lotes, historial de actividad y flujos de aprobación.

> **Diferencia con Stepper (§8.23):** el Stepper guía un flujo *activo* del usuario (pasos a completar). El Timeline muestra el *estado histórico* de un proceso que ya comenzó — el usuario observa, no opera.

### Variantes

| Variante | Descripción | Caso de uso |
|---|---|---|
| **Vertical** | Eventos apilados de arriba a abajo (más reciente arriba o abajo según contexto) | Historial de actividad, trazabilidad de lote, log de documentos |
| **Horizontal** | Eventos en línea de izquierda a derecha | Proceso de aprobación, etapas de exportación, tracker de estado |

### Anatomía del ítem vertical

```
  ●  ← dot (12px o 28px con ícono)
  │  ← línea conectora (2px)
  ●

Cada ítem:
  [dot + línea]  [título]  [badge?]  [tiempo]
                 [body / descripción?]
                 [tarjeta de detalle?]
```

### Tipos de dot

| Tipo | Visual | Cuándo usar |
|---|---|---|
| `default` | `12px`, borde `theme.primary`, fondo `surface.default` | Evento neutral, activo |
| `filled` | `12px`, sólido `theme.primary` | Paso actual en progreso |
| `success` | `12px`, sólido `status.success` | Evento completado exitosamente |
| `warning` | `12px`, sólido `status.warning` | Evento con alerta o atención requerida |
| `error` | `12px`, sólido `status.error` | Evento fallido, rechazo, problema |
| `neutral` | `12px`, sólido `border.default` | Evento informativo sin estado crítico |
| `pending` | `12px`, borde `border.default`, fondo `surface.default` | Paso futuro, aún no ocurrido |
| `icon` | `28px`, círculo con ícono `14px` | Eventos de sistema con categoría visual clara |

### Tipos de línea conectora

| Tipo | CSS | Cuándo usar |
|---|---|---|
| `default` | `2px solid border.subtle` | Evento pendiente o neutral |
| `complete` | `2px solid theme.primary` + `opacity: 0.4` | Tramo entre eventos completados |
| `dashed` | `2px dashed border.subtle` | Tramo hacia eventos futuros / pendientes |

### Specs del ítem

| Propiedad | Valor |
|---|---|
| Ancho columna conector | `32px` |
| Dot default | `12×12px` · border `2px` |
| Dot icon | `28×28px` · border `2px` · `radius.full` |
| Ícono dentro del dot | `14px` |
| Gap conector → contenido | `space.4` — 16px |
| Padding inferior entre ítems | `space.5` — 20px (0 en el último) |
| Alineación del dot | `margin-top: 3px` para alinear con la primera línea del título |
| Tipografía título | `Body small` — 14px / 600 |
| Tipografía tiempo | `Caption` — 12px · `text.disabled` |
| Tipografía body | `13px` / 400 · `text.secondary` |

### Tarjeta de detalle

Cuando un evento tiene información adicional, se muestra en una tarjeta bajo el título:

| Propiedad | Valor |
|---|---|
| Fondo | `background.subtle` (dark: `surface.elevated`) |
| Borde | `1px solid border.subtle` |
| Border radius | `radius.sm` — 8px |
| Padding | `10px 12px` |
| Tipografía | `13px` / 400 · `text.secondary` |
| Margin top | `6px` desde el body del ítem |

### Separadores de fecha (agrupación)

Para timelines con muchos eventos, agrupar por fecha con un separador:

```
HOY ─────────────────────────────
  ● Visita registrada — 09:45
  ○ Documento actualizado — 08:12

AYER ────────────────────────────
  ● Lote aprobado — 16:30
```

| Propiedad | Valor |
|---|---|
| Tipografía label | `Overline` — 11px / 600 · `text.disabled` |
| Línea | `1px solid border.subtle` |
| Margin bottom | `space.4` — 16px |

### Variante horizontal

En la variante horizontal el conector gira 90° — la línea es horizontal y los dots quedan alineados en una fila. Los ítems crecen hacia abajo con el contenido de texto.

| Propiedad | Valor |
|---|---|
| Dot size | `16px` (más pequeño que vertical para no dominar) |
| Línea horizontal | `2px` · mismo color-semántico que vertical |
| Min-width por ítem | `80px` (evitar textos muy apretados) |
| Texto centrado | Sí — `text-align: center` |
| Scroll | `overflow-x: auto` si hay muchos pasos |

### Accesibilidad

```tsx
<ol aria-label="Historial de trazabilidad del lote">
  {events.map(ev => (
    <li key={ev.id}>
      <time dateTime={ev.isoDate}>{ev.displayDate}</time>
      <span>{ev.title}</span>
      {ev.body && <p>{ev.body}</p>}
    </li>
  ))}
</ol>
```

- Usar `<ol>` (lista ordenada) — los eventos tienen un orden significativo.
- Cada `<time>` lleva `dateTime` con la fecha en formato ISO para lectores de pantalla.
- Los dots son decorativos — `aria-hidden="true"` en el SVG o `<div>`.

### Snippet React (estructura base)

```tsx
interface TimelineEvent {
  id: string;
  title: string;
  date: string;         // display text
  isoDate: string;      // ISO 8601 para <time>
  body?: string;
  detail?: ReactNode;   // tarjeta de detalle
  dot?: 'default' | 'filled' | 'success' | 'warning' | 'error' | 'neutral' | 'pending' | 'icon';
  icon?: ReactNode;     // solo si dot === 'icon'
  badge?: { label: string; variant: 'success' | 'warning' | 'error' | 'info' | 'neutral' };
  lineStyle?: 'default' | 'complete' | 'dashed';
}

interface TimelineProps {
  events: TimelineEvent[];
  orientation?: 'vertical' | 'horizontal';
  groupByDate?: boolean;
}
```

### Dark mode

| Elemento | Light | Dark |
|---|---|---|
| Línea `default` / `pending` | `border.subtle` (#E5E7EB) | `border.subtle` dark (#334155) |
| Línea `complete` | `theme.primary` (opacity 0.4) | `theme.primary` dark (opacity 0.4) |
| Dot `default` borde | `theme.primary` | `theme.primary` dark |
| Dot `success/warning/error` fondo | token status correspondiente | token status dark correspondiente |
| Tarjeta de detalle fondo | `background.subtle` (#F3F4F6) | `surface.elevated` (#1F2937) |
| Tarjeta de detalle borde | `border.subtle` | `border.subtle` dark (#334155) |
| Separador de fecha | `border.subtle` | `border.subtle` dark |

Todos los cambios son automáticos si se usan los tokens semánticos — no se requieren clases dark adicionales en el componente.

### Reglas do / don't

- **Do:** ordenar los eventos del más reciente al más antiguo en timelines de historial (scroll hacia abajo = pasado).
- **Do:** ordenar del más antiguo al más reciente en timelines de progreso/aprobación (izquierda/arriba = inicio).
- **Do:** usar `dashed` en los tramos hacia eventos pendientes — comunica incertidumbre visual.
- **Do:** limitar la tarjeta de detalle a datos clave — máximo 3–4 líneas.
- **Don't:** mezclar orientación horizontal y vertical en el mismo componente.
- **Don't:** usar más de 4 variantes de dot en el mismo timeline — reduce la legibilidad semántica.
- **Don't:** usar Timeline para mostrar solo 1 o 2 eventos — una card de detalle es suficiente.
- **Don't:** animar los dots individualmente — distrae del contenido informativo.

---

## 8.32 Iconografía — especificación

### 8.32.1 Set oficial

Freshkampo adopta **Heroicons v2** (MIT License) como set principal en todas las plataformas web. Para React Native se usa la misma librería bajo su wrapper oficial (`react-native-heroicons`).

**Razones de elección:**
- Trazo limpio en 24px sin antialiasing artefactos
- Variante `outline` para UI general y `solid` para estados activos/selected
- Sin serif ni decoraciones complejas — funciona bien a tamaños pequeños
- Árbol sacudido (tree-shakeable) en React/Angular/Next.js

**Sets alternativos permitidos** (solo si Heroicons no cubre el ícono):
| Set | Plataforma | Restricción |
|---|---|---|
| Material Symbols (outlined) | Web / Angular | Peso 300, óptico 24 |
| Phosphor Icons (regular) | Web / RN | Solo íconos sin equivalente en Heroicons |
| React Native Vector Icons | Solo RN legacy | Únicamente si la app ya lo tenía previamente |

> **Regla:** No mezclar más de un set alternativo por pantalla. Documentar en `DESIGN_EXCEPTIONS.md` del repositorio del proyecto (ver §12.5 para el formato y proceso de excepción) si se usa otro set.

---

### 8.32.2 Escala de tamaños

| Tamaño | Token | CSS/RN | Uso |
|---|---|---|---|
| 12 px | `icon.xs` | `fontSize: 12` | Íconos dentro de badges o chips muy compactos |
| 16 px | `icon.sm` | `fontSize: 16` | Texto inline, sufijo/prefijo en inputs, breadcrumbs |
| 20 px | `icon.md` | `fontSize: 20` | **Default UI** — botones, labels, table actions, menús |
| 24 px | `icon.lg` | `fontSize: 24` | Encabezados, nav items activos, cards de acción |
| 32 px | `icon.xl` | `fontSize: 32` | Feature highlights, títulos de módulo |
| 48 px | `icon.2xl` | `fontSize: 48` | Empty states, onboarding, splash ilustrativo |

**Alineación vertical:** los íconos inline deben usar `vertical-align: middle` o `alignItems: 'center'` para alinearse visualmente con el texto base.

**Stroke vs fill:**
- Usar variante `outline` (stroke 1.5) en estado predeterminado
- Usar variante `solid` (filled) en estado activo, seleccionado o para énfasis

```css
/* Tokens de tamaño en CSS */
:root {
  --icon-xs:  12px;
  --icon-sm:  16px;
  --icon-md:  20px;
  --icon-lg:  24px;
  --icon-xl:  32px;
  --icon-2xl: 48px;
}
```

---

### 8.32.3 Color de íconos

**Regla:** los íconos nunca tienen color hardcodeado. Siempre heredan de un token semántico.

| Contexto | Token de color | Uso |
|---|---|---|
| Ícono de UI general | `color.text.primary` | Menús, labels, listas |
| Ícono secundario / decorativo | `color.text.secondary` | Flechas de expansión, indicadores secundarios |
| Ícono deshabilitado | `color.text.disabled` | Estado disabled de inputs, botones |
| Ícono sobre fondo primario | `theme.onPrimary` | Íconos dentro de botones `variant="primary"` |
| Ícono de error | `color.status.error` | Íconos de validación fallida, alerts de error |
| Ícono de éxito | `color.status.success` | Confirmaciones, estados OK |
| Ícono de advertencia | `color.status.warning` | Avisos, alertas amarillas |
| Ícono de información | `color.status.info` | Tooltips, modales informativos |
| Ícono temático | `theme.primary` | Íconos de navegación activa, destacados |

> **Nota:** los tokens `color.text.primary` y `color.text.secondary` son los únicos válidos para íconos de UI. No existen `color.text.default` ni `color.text.subtle` en el sistema — cualquier referencia a ellos debe reemplazarse.

```tsx
// React — uso correcto con token
<ChevronRightIcon
  className="w-5 h-5 text-[var(--fk-global-text-secondary)]"
  aria-hidden="true"
/>

// React — ícono funcional con label accesible
<button onClick={handleClose} aria-label="Cerrar modal">
  <XMarkIcon className="w-5 h-5 text-[var(--fk-global-text-primary)]" />
</button>
```

---

### 8.32.4 Accesibilidad de íconos

| Caso | Implementación | Por qué |
|---|---|---|
| Ícono puramente decorativo | `aria-hidden="true"` | No añade información al usuario de lector de pantalla |
| Ícono funcional sin texto visible | `aria-label="Descripción"` en el contenedor interactivo | El lector lee la acción, no el ícono |
| Ícono acompañando texto visible | `aria-hidden="true"` en el ícono | El texto ya describe la acción |
| Ícono de estado (error/éxito) | `role="img"` + `aria-label` | Comunica semántica de estado |

```tsx
// ✅ Correcto — ícono decorativo
<InformationCircleIcon className="w-5 h-5" aria-hidden="true" />

// ✅ Correcto — botón solo con ícono
<button aria-label="Eliminar registro">
  <TrashIcon className="w-5 h-5" aria-hidden="true" />
</button>

// ✅ Correcto — ícono de estado
<CheckCircleIcon
  role="img"
  aria-label="Guardado correctamente"
  className="w-6 h-6 text-[var(--fk-global-status-success)]"
/>

// ❌ Incorrecto — ícono funcional sin label
<TrashIcon onClick={handleDelete} className="w-5 h-5" />
```

---

### 8.32.5 Mapeo semántico Freshkampo

Íconos con significado fijo dentro del ecosistema Freshkampo. Toda la plataforma debe usar estos íconos para estas acciones — nunca sustituirlos por sinónimos visuales.

| Acción / concepto | Heroicon recomendado | Variante | Notas |
|---|---|---|---|
| Visita de campo | `MapPinIcon` | outline/solid | Color `theme.primary` cuando está activo |
| Finca / predio | `HomeModernIcon` | outline | |
| Cosecha / lote | `ArchiveBoxIcon` | outline | |
| Documento / aprobación | `DocumentCheckIcon` | outline/solid | Solid cuando aprobado |
| Alerta de calidad | `ExclamationTriangleIcon` | solid | Color `status.warning` |
| Exportar (Excel/PDF) | `ArrowDownTrayIcon` | outline | |
| Filtros | `FunnelIcon` | outline/solid | Solid cuando hay filtros activos |
| Buscar | `MagnifyingGlassIcon` | outline | |
| Menú / hamburger | `Bars3Icon` | outline | Solo mobile |
| Cerrar / descartar | `XMarkIcon` | outline | |
| Confirmar / guardar | `CheckIcon` | outline | |
| Editar | `PencilSquareIcon` | outline | |
| Eliminar | `TrashIcon` | outline | Solo con confirmación previa |
| Agregar | `PlusIcon` | outline | |
| Navegar atrás | `ChevronLeftIcon` | outline | |
| Expandir / colapsar | `ChevronDownIcon` | outline | Rotar 180° cuando expandido |
| Configuración | `Cog6ToothIcon` | outline | |
| Usuario / perfil | `UserCircleIcon` | outline/solid | |
| Notificación | `BellIcon` | outline/solid | Solid con dot cuando hay alertas |
| Cerrar sesión | `ArrowRightOnRectangleIcon` | outline | |
| Calendario / fecha | `CalendarDaysIcon` | outline | |
| Gráfica / reporte | `ChartBarIcon` | outline | |
| Inventario / stock | `CubeIcon` | outline | |
| Camión / transporte | `TruckIcon` | outline | |

---

### 8.32.6 Implementación por plataforma

#### React / Next.js

```bash
npm install @heroicons/react
```

```tsx
// Importar solo los íconos usados (tree-shaking automático)
import { MapPinIcon, DocumentCheckIcon } from '@heroicons/react/24/outline';
import { BellIcon } from '@heroicons/react/24/solid';

// Wrapper para íconos con tamaño desde token
interface IconProps {
  icon: React.ComponentType<React.SVGProps<SVGSVGElement>>;
  size?: 'xs' | 'sm' | 'md' | 'lg' | 'xl' | '2xl';
  className?: string;
  'aria-label'?: string;
  'aria-hidden'?: boolean | 'true' | 'false';
}

const sizeMap: Record<string, string> = {
  xs: 'w-3 h-3',   // 12px
  sm: 'w-4 h-4',   // 16px
  md: 'w-5 h-5',   // 20px — default
  lg: 'w-6 h-6',   // 24px
  xl: 'w-8 h-8',   // 32px
  '2xl': 'w-12 h-12', // 48px
};

export function Icon({
  icon: IconComponent,
  size = 'md',
  className = '',
  ...props
}: IconProps) {
  return (
    <IconComponent
      className={`${sizeMap[size]} ${className}`}
      {...props}
    />
  );
}

// Uso
<Icon icon={MapPinIcon} size="lg" className="text-[var(--fk-theme-primary)]" aria-hidden="true" />
```

#### Angular

```bash
npm install @ng-icons/core @ng-icons/heroicons
```

```typescript
// app.config.ts
import { ApplicationConfig } from '@angular/core';
import { provideIcons } from '@ng-icons/core';
import { heroMapPin, heroDocumentCheck, heroBell, heroTrash,
         heroMagnifyingGlass, heroFunnel } from '@ng-icons/heroicons/outline';
import { heroBellSolid, heroMapPinSolid } from '@ng-icons/heroicons/solid';

export const appConfig: ApplicationConfig = {
  providers: [
    provideIcons({
      heroMapPin, heroDocumentCheck, heroBell, heroTrash,
      heroMagnifyingGlass, heroFunnel,
      heroBellSolid, heroMapPinSolid,
    }),
  ],
};
```

Los íconos se dimensionan con las clases Tailwind del sistema (`size-*`) y se colorean con tokens semánticos mapeados en `tailwind.config.ts`:

```html
<!-- Ícono decorativo con color temático (Tailwind) -->
<ng-icon name="heroMapPin" size="24"
         class="text-theme-primary shrink-0" aria-hidden="true" />

<!-- Ícono de estado — texto secundario -->
<ng-icon name="heroCalendarDays" size="16"
         class="text-text-secondary" aria-hidden="true" />

<!-- Botón solo-ícono accesible -->
<button class="p-space-2 rounded-md hover:bg-theme-primary-soft
               focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-border-focus
               transition-colors duration-fast"
        aria-label="Eliminar registro">
  <ng-icon name="heroTrash" size="20"
           class="text-error" aria-hidden="true" />
</button>

<!-- Ícono activo en navegación → variante solid -->
<ng-icon [name]="isActive ? 'heroMapPinSolid' : 'heroMapPin'" size="24"
         [class]="isActive ? 'text-theme-primary' : 'text-text-secondary'" aria-hidden="true" />

<!-- Ícono de notificación con dot -->
<div class="relative">
  <ng-icon [name]="hasAlerts ? 'heroBellSolid' : 'heroBell'" size="24"
           class="text-text-primary" aria-hidden="true" />
  @if (hasAlerts) {
    <span class="absolute top-0 right-0 w-2 h-2 rounded-full bg-error"
          role="status" aria-label="Tienes alertas pendientes"></span>
  }
</div>
```

Los tamaños de ícono se mapean a clases Tailwind `size-*` (disponibles en **Tailwind v3.3+**). Para proyectos en v3.2 o inferior, usar clases `w-* h-*` equivalentes o actualizar Tailwind:

```html
<!-- Equivalencias icon.* → Tailwind size-* -->
<!-- icon.xs  → size-3   (12px) -->
<!-- icon.sm  → size-4   (16px) -->
<!-- icon.md  → size-5   (20px) default -->
<!-- icon.lg  → size-6   (24px) -->
<!-- icon.xl  → size-8   (32px) -->
<!-- icon.2xl → size-12  (48px) -->

<ng-icon name="heroArchiveBox" size="48"
         class="text-text-secondary mx-auto" aria-hidden="true" />
<!-- empty state: icon.2xl + text-text-secondary -->
```

> **Regla:** nunca usar `class="text-[#296199]"` en un ícono Angular. Siempre usar el alias de token Tailwind (`text-theme-primary`, `text-error`, `text-text-secondary`, etc.).

#### React Native / Expo

```bash
npx expo install react-native-heroicons react-native-svg
```

```tsx
// components/Icon.tsx
import { MapPinIcon } from 'react-native-heroicons/outline';
import { BellIcon as BellSolidIcon } from 'react-native-heroicons/solid';
import { useTheme } from '@/context/ThemeContext';

const iconSizeMap = {
  xs: 12,
  sm: 16,
  md: 20,  // default
  lg: 24,
  xl: 32,
  '2xl': 48,
} as const;

interface NativeIconProps {
  icon: React.ComponentType<{ size?: number; color?: string; strokeWidth?: number }>;
  size?: keyof typeof iconSizeMap;
  color?: string;
  variant?: 'outline' | 'solid';
  accessibilityLabel?: string;
}

export function Icon({ icon: IconComponent, size = 'md', color, accessibilityLabel }: NativeIconProps) {
  const { base } = useTheme();
  return (
    <IconComponent
      size={iconSizeMap[size]}
      color={color ?? base.color.text.primary}
      strokeWidth={1.5}
      accessibilityLabel={accessibilityLabel}
      accessibilityRole={accessibilityLabel ? 'image' : undefined}
    />
  );
}

// Uso
<Icon icon={MapPinIcon} size="lg" color={theme.primary} accessibilityLabel="Ubicación de visita" />
```

---

### 8.32.7 Reglas de uso y anti-patterns

**✅ Hacer:**
- Importar solo los íconos que se usan (tree-shaking)
- Usar el wrapper `Icon` / `FKIcon` del proyecto — no el componente crudo directamente
- Incluir `aria-hidden="true"` en todos los íconos decorativos
- Usar `aria-label` en el botón/contenedor interactivo — no en el SVG
- Cambiar de `outline` a `solid` para indicar estado activo/seleccionado
- Dimensionar con los tokens `icon.*` — nunca valores ad hoc

**❌ No hacer:**
- `<img src="icon.png">` para íconos de UI — siempre SVG inline o componente
- Escalar íconos SVG con CSS `transform: scale()` — perderán nitidez en retina
- Usar el mismo ícono para conceptos distintos en la misma pantalla
- Combinar 3 sets iconográficos diferentes en la misma vista
- Colorear con hex hardcodeado — siempre usar token semántico
- Íconos menores de 12px — ilegibles en pantallas de alta densidad

---

## 9. Catálogo de sub-marcas por fruta

Cada tema conserva el estilo estructural del sistema y altera únicamente la capa de identidad. Los tokens completos de cada tema están en archivos separados — ver el bloque **ANTES DE USAR** al inicio de este documento.

| # | Tema | Personalidad | Uso recomendado | Color primario | Archivo |
|---|---|---|---|---|---|
| 9.1 | Zarzamora | Elegante, tecnológica y premium | Productos analíticos, premium o ejecutivos | `#7862A6` | `DS_Tema_Zarzamora.md` |
| 9.2 | Arándano | Balanceada, confiable y muy digital | Producto core, dashboards y módulos transversales | `#296199` | `DS_Tema_Arandano.md` |
| 9.3 | Frambuesa | Cercana, cálida y humana | Flujos relacionales, campañas y adopción | `#BD4264` | `DS_Tema_Frambuesa.md` |
| 9.4 | Fresa | Energética, comercial y directa | Operación, ventas y CTA de alta prioridad | `#C83F30` | `DS_Tema_Fresa.md` |
| 9.5 | Higo | Sofisticada, distintiva y con carácter | Paneles ejecutivos y productos diferenciados | `#68407B` | `DS_Tema_Higo.md` |
| 9.6 | Espárrago | Natural, sostenible y de campo | Trazabilidad, sostenibilidad y campo | `#607B32` | `DS_Tema_Esparrago.md` |
| 9.7 | Aguacate | Orgánica, agro y con mucha identidad | Cadena productiva, origen y operaciones agro | `#51583C` | `DS_Tema_Aguacate.md` |

---

## 10. Layout y responsive

### 10.1 Breakpoints oficiales

| Token | Valor | Dispositivo de referencia |
|---|---|---|
| `breakpoint.xs` | `< 640px` | Mobile portrait (base, no se define media query) |
| `breakpoint.sm` | `640px` | Mobile landscape, dispositivos pequeños |
| `breakpoint.md` | `768px` | Tablet portrait |
| `breakpoint.lg` | `1024px` | Tablet landscape, desktop pequeño |
| `breakpoint.xl` | `1280px` | Desktop estándar |
| `breakpoint.2xl` | `1440px` | Desktop amplio |

El sistema es **mobile-first**: los estilos base se escriben para `xs` y se sobreescriben progresivamente con `min-width`.

> **Ancho mínimo soportado:** `320px`. En pantallas más estrechas el sistema no garantiza layout correcto — no se diseña para ellas. Los tokens de spacing base se mantienen en `space.4` (16px) como mínimo.

### 10.2 Anchos de contenedor y padding de página

| Breakpoint | Ancho máximo del contenedor | Padding lateral de página |
|---|---|---|
| `xs` (< 640px) | `100%` | `space.4` — 16px |
| `sm` (≥ 640px) | `100%` | `space.5` — 20px |
| `md` (≥ 768px) | `100%` | `space.6` — 24px |
| `lg` (≥ 1024px) | `960px` | `space.8` — 32px |
| `xl` (≥ 1280px) | `1200px` | `space.8` — 32px |
| `2xl` (≥ 1440px) | `1360px` | `space.12` — 48px |

### 10.3 Sistema de columnas

El sistema usa una grilla de **12 columnas** en desktop y se colapsa progresivamente hacia mobile.

| Breakpoint | Columnas | Gutter | Uso típico |
|---|---|---|---|
| `xs` | 4 cols | `space.4` (16px) | 1 columna de contenido completo |
| `sm` | 4 cols | `space.4` (16px) | 1–2 columnas |
| `md` | 8 cols | `space.5` (20px) | 2–3 columnas |
| `lg` | 12 cols | `space.6` (24px) | 3–4 columnas, sidebar |
| `xl` | 12 cols | `space.6` (24px) | Layouts completos |
| `2xl` | 12 cols | `space.8` (32px) | Layouts amplios |

**Regla:** nunca diseñar para columnas fraccionadas (ej: 2.5 cols). Usar siempre unidades enteras de columna.

### 10.4 Patrones de layout nombrados

Estos son los patrones estructurales que el sistema reconoce. Cada pantalla debe poder identificarse con uno de ellos.

#### Full width
Contenido ocupa el 100% del contenedor. Usado en tablas, formularios simples, vistas de detalle.
```
|←————————————— 12 cols —————————————→|
```

#### Centered narrow
Contenido centrado con ancho limitado. Ideal para formularios de autenticación, confirmaciones, onboarding.
```
|← 2 ←|←——————— 8 cols ————————→|→ 2 →|
```

#### Sidebar + content
Navegación lateral fija + área de contenido. Solo en `lg` en adelante.
```
|← side nav (2–3 cols) →|← contenido (9–10 cols) →|
```
En `md` y menor: el side nav colapsa a topbar o drawer.

#### Two column
Dos áreas equilibradas. Usado en formularios de dos paneles, comparativas.
```
|←——— 6 cols ———→|←——— 6 cols ———→|
```
En `md`: colapsa a full width apilado.

#### Dashboard grid
Área de KPIs + área de gráficas + tabla. El patrón más complejo del sistema.
```
xs/sm  : [KPI][KPI] / [KPI][KPI] — 2 cols
md     : [KPI][KPI][KPI] — 3 cols
lg+    : [KPI][KPI][KPI][KPI] — 4 cols

         [  Gráfica principal (8 cols)  ][Secundaria (4 cols)]
         [          Tabla (12 cols)                          ]
```

#### Card grid
Grid de tarjetas homogéneas. Usado en catálogos, listados de módulos.
```
xs  : 1 col
sm  : 2 cols
lg  : 3 cols
xl  : 4 cols
```
Nunca más de 4 columnas de cards en una vista.

### 10.5 Ritmo vertical entre secciones

El espaciado vertical entre bloques sigue esta escala según el peso jerárquico:

| Separación entre | Espacio |
|---|---|
| Elementos dentro de un componente | `space.2`–`space.3` (8–12px) |
| Campos dentro de un formulario | `space.4`–`space.5` (16–20px) |
| Grupos de campos | `space.6` (24px) |
| Componentes dentro de una sección | `space.6`–`space.8` (24–32px) |
| Secciones de una vista | `space.8`–`space.10` (32–40px) |
| Bloques mayores / separación de módulos | `space.12`–`space.16` (48–64px) |

### 10.6 Comportamiento por plataforma

#### Web (React, Angular, Next.js)
- Diseño mobile-first con `min-width` media queries.
- Side nav visible desde `lg` (`1024px`); en menor colapsa a drawer.
- Topbar siempre visible; sticky en scroll con `z.sticky`.
- Modales centradas en viewport desde `md`; en `xs` ocupan pantalla completa como bottom sheet.

#### Tablet (iPad / Android tablet)
- Tratar como `md`–`lg` dependiendo de orientación.
- Portrait (`768px`): layout de dos columnas máximo.
- Landscape (`1024px`): puede usar sidebar colapsada.
- Los touch targets mantienen `control.md` (44px) sin excepción.

#### React Native / Expo
- No existen breakpoints de CSS. Se usa `useWindowDimensions` para obtener `width` y derivar el layout.
- Los tokens de spacing y radios se usan directamente como números (sin `px`).
- El padding de página en mobile es `tokens.space[4]` (16) en todos los casos.
- SafeArea se maneja con `useSafeAreaInsets` de `react-native-safe-area-context`. El sistema no define los insets — los consume.
- Bottom tab bar: altura mínima `56px` + inset inferior de SafeArea.
- Las listas largas usan `FlatList` o `SectionList`; nunca `ScrollView` con `map`.

### 10.7 CSS utilitario de layout (referencia)

```css
/* Contenedor principal */
.fk-container {
  width: 100%;
  margin-inline: auto;
  padding-inline: var(--fk-space-4);
}
@media (min-width: 640px)  { .fk-container { padding-inline: var(--fk-space-5); } }
@media (min-width: 768px)  { .fk-container { padding-inline: var(--fk-space-6); } }
@media (min-width: 1024px) { .fk-container { max-width: 960px;  padding-inline: var(--fk-space-8); } }
@media (min-width: 1280px) { .fk-container { max-width: 1200px; } }
@media (min-width: 1440px) { .fk-container { max-width: 1360px; padding-inline: var(--fk-space-12); } }

/* Grilla base */
.fk-grid {
  display: grid;
  gap: var(--fk-space-4);
  grid-template-columns: repeat(4, 1fr);
}
@media (min-width: 768px)  { .fk-grid { grid-template-columns: repeat(8, 1fr);  gap: var(--fk-space-5); } }
@media (min-width: 1024px) { .fk-grid { grid-template-columns: repeat(12, 1fr); gap: var(--fk-space-6); } }

/* Patrones de layout */
.fk-layout-sidebar {
  display: grid;
  grid-template-columns: 1fr;
}
@media (min-width: 1024px) {
  .fk-layout-sidebar {
    grid-template-columns: 240px 1fr;
    gap: 0;
  }
}

.fk-layout-centered {
  grid-column: 1 / -1;
}
@media (min-width: 768px) {
  .fk-layout-centered {
    grid-column: 2 / 8; /* 6 de 8 columnas centradas */
  }
}
@media (min-width: 1024px) {
  .fk-layout-centered {
    grid-column: 3 / 11; /* 8 de 12 columnas centradas */
  }
}

/* Dashboard KPI row */
.fk-kpi-grid {
  display: grid;
  gap: var(--fk-space-4);
  grid-template-columns: repeat(2, 1fr);
}
@media (min-width: 768px)  { .fk-kpi-grid { grid-template-columns: repeat(3, 1fr); } }
@media (min-width: 1024px) { .fk-kpi-grid { grid-template-columns: repeat(4, 1fr); } }

/* Card grid */
.fk-card-grid {
  display: grid;
  gap: var(--fk-space-4);
  grid-template-columns: 1fr;
}
@media (min-width: 640px)  { .fk-card-grid { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 1024px) { .fk-card-grid { grid-template-columns: repeat(3, 1fr); } }
@media (min-width: 1280px) { .fk-card-grid { grid-template-columns: repeat(4, 1fr); } }
```

---

## 11. Accesibilidad mínima obligatoria

- Touch target mínimo de `44 × 44px` en todos los elementos interactivos.
- Foco visible siempre presente: `2px solid border.focus`, nunca dependiente solo del color.
- Estados críticos combinan: color + texto + iconografía (no solo uno de los tres).
- Tamaño mínimo de texto funcional: `12px` (`Caption`). Nunca debajo de este valor en interfaces.
- Contraste mínimo WCAG AA: `4.5:1` para texto normal, `3:1` para texto grande (`18px+` o `14px bold`).
- Los ajustes de contraste de esta guía tienen prioridad sobre el color original si hay conflicto.
- Todos los íconos funcionales deben tener `aria-label` o `title` equivalente.
- No depender del color como único diferenciador de estado (ej: error debe tener ícono + texto, no solo borde rojo).
- Respetar `prefers-reduced-motion` en web; consultar `AccessibilityInfo` en React Native.

### 11.1 Reglas anti-pattern de contraste (v2.1)

Patrones que introducen fallos de contraste silenciosos y están **prohibidos** en el sistema:

| Anti-pattern | Por qué falla | Alternativa correcta |
|---|---|---|
| `text-white/70` sobre `bg-theme-primary` | Blanco al 70% da ~4.08:1 ❌ | `text-theme-on-primary` (blanco sólido, ratio ≥ 6:1) |
| `text-white/40` sobre `bg-theme-primary` | Solo 2.36:1 ❌ | `text-theme-on-primary` + diferencia por tamaño/peso |
| `text-theme-accent` sobre `bg-theme-primary` | Acento sobre primario = 1.04:1 ❌ (arandano) | `text-theme-on-primary` en footer/hero |
| `text-text-secondary` hardcodeado `#6B7280` | 4.43:1 sobre surface-tint — falla por 0.07:1 ❌ | Token actualizado a `#4B5563` (7.08:1) — usar `var(--fk-global-text-secondary)` siempre |
| `text-gray-900` sobre `bg-theme-accent` | Falla para arandano (2.66:1) ❌ | `text-theme-on-accent` (resuelto por tema) |
| Cualquier `text-*/{opacidad}` sobre fondo de color | El color efectivo depende del fondo y varía entre temas | Token sólido con contraste verificado |

**Regla mnemotécnica:**
- Sobre `bg-theme-primary` → usar **`text-theme-on-primary`** siempre (nunca opacity, nunca accent)
- Sobre `bg-theme-accent` → usar **`text-theme-on-accent`** siempre (nunca gray-*, nunca opacity)
- Sobre `bg-theme-surface-tint` / `bg-surface` / `bg-bg-default` → usar **`text-text-primary`** o **`text-text-secondary`** (token, no hex)

> **Caso especial fresa:** `--fk-theme-on-accent` (#FFFFFF sobre `#D74B36`) da 4.24:1 — pasa para texto grande/bold ≥ 14px bold pero falla para texto normal. **No usar `bg-theme-accent` con cuerpo de texto pequeño en el tema fresa.** Usar `bg-theme-primary-soft` como alternativa para cards con cuerpo de texto.

---

### 11.2 Accesibilidad de campo — escala de texto in-app y alto contraste (v2.1)

Gran parte de los usuarios de las apps Freshkampo trabaja a pleno sol, con pantallas de brillo
reducido para ahorrar batería, o son adultos mayores que no saben cambiar el ajuste de fuente del
sistema operativo. Estos dos mecanismos son **contrato oficial multiplataforma**, no una
particularidad de un solo proyecto — implementados como referencia en
`fe-GrowersApp-react/src/design-system/theme/ThemeContext.tsx` y `tokens/colors.ts`.

#### Escala de texto elegida dentro de la app

A diferencia del ajuste de accesibilidad del sistema operativo (que la app también debe respetar,
vía `allowFontScaling` en RN o `rem` en web), este es un selector **propio de la app**, persistido,
pensado para quien no sabe llegar al ajuste de accesibilidad del SO:

| Token / API | Valor | Detalle |
|---|---|---|
| Escalas ofrecidas | `[1, 1.15, 1.3]` | 3 pasos — normal / grande / muy grande |
| Persistencia | `settings:ui_font_scale` en almacenamiento clave-valor del dispositivo | Se rehidrata al abrir la app |
| Techo combinado (in-app × SO) | `MAX_FONT_SCALE = 1.5` | Evita que la UI se rompa cuando ambos ajustes se combinan — aplicar como `maxFontSizeMultiplier` (RN) o `clamp()` en CSS |
| Corrección de `line-height` | Manual | El multiplicador escala el tamaño de fuente pero no la caja de línea automáticamente — recalcular `lineHeight` al aplicar la escala |
| Controles | `minHeight`, no `height` | Los contenedores deben envolver el texto ya escalado sin recortarlo |

**Web / Angular / React:** equivalente con una clase o atributo en el elemento raíz
(`data-text-scale="1.15"`) que multiplica una variable CSS base (`font-size: calc(1rem * var(--fk-text-scale))`), persistida en `localStorage`.

#### Modo alto contraste

Toggle persistido, independiente del modo claro/oscuro, que **solo** ajusta neutrales de texto y
borde — nunca los tokens de marca (`theme.*`) ni el semáforo de estado (`status.*`), para no alterar
el significado de los colores:

| Token base | Ajuste en alto contraste (light) | Ajuste en alto contraste (dark) |
|---|---|---|
| `text.primary` | Refuerza hacia negro puro | Refuerza hacia blanco puro |
| `text.secondary` | Sube contraste ~1-2 pasos | Sube contraste ~1-2 pasos |
| `text.disabled` (`textMuted`) | Sube contraste manteniendo la jerarquía | Sube contraste manteniendo la jerarquía |
| `border.subtle` / `border.default` / `border.strong` | Se oscurecen para marcarse más sobre `surface` | Se aclaran para marcarse más sobre `surface` |

**Regla:** el modo alto contraste es un *override* del set de tokens activo (`{ ...colors, ...highContrastOverrides }`), no un tema nuevo — cualquiera de las 7 sub-marcas puede combinarse con alto contraste sin definir valores propios.

**Web / Angular / React:** equivalente con `data-contrast="high"` en el elemento raíz, redefiniendo
solo las custom properties de texto y borde (`--fk-global-text-*`, `--fk-global-border-*`), nunca
`--fk-theme-*` ni `--fk-global-status-*`.

---

## 12. Gobernanza y excepciones

TI es el área dueña de la guía. Diseño y desarrollo implementan con la misma fuente de verdad.

**Reglas base:**
- Se permiten nuevos temas solo mediante solicitud formal y definición completa de todos los tokens del catálogo de sub-marca.
- Se permiten nuevos componentes únicamente mediante el proceso RFC definido en esta sección.
- La recomendación de usar Arándano como base del producto principal es sugerencia estratégica, no obligación.
- Las excepciones visuales se documentan a nivel de componente, nunca a nivel de pantalla aislada.
- Cualquier valor que no esté en esta guía y sea necesario debe escalarse a TI antes de implementarse, no derivarse localmente.
- Los valores hardcodeados detectados en una revisión de código son un bloqueante, no una advertencia.

---

### 12.1 Versionado del sistema

El sistema usa versionado semántico (`MAJOR.MINOR.PATCH`):

| Tipo | Cuándo | Ejemplo |
|---|---|---|
| `MAJOR` | Renombrado de tokens, eliminación de componentes, cambio de convención de nombrado | `v1 → v2` |
| `MINOR` | Nuevos tokens, nuevos componentes, nuevos temas, nuevos patrones | `v2.0 → v2.1` |
| `PATCH` | Correcciones de contraste, ajustes de valor sin renombrar, clarificaciones de texto | `v2.1.0 → v2.1.1` |

**Reglas de notificación:**
- Cambio `MAJOR`: notificar a todos los equipos con mínimo **2 semanas** de anticipación y publicar guía de migración.
- Cambio `MINOR`: notificar en el canal de TI con el changelog al momento de publicar.
- Cambio `PATCH`: registrar en el changelog, sin notificación activa.

---

### 12.2 Proceso RFC para nuevos componentes

RFC = *Request for Component*. Toda incorporación de un componente nuevo al sistema sigue este proceso.

> **Registro de RFC:** el historial completo de RFCs vive en el repositorio del design system (`fk-design-system/`) bajo el directorio `rfcs/`. Cada RFC es un archivo Markdown nombrado `RFC-NNN-nombre-componente.md` usando la plantilla de esta sección. El número de RFC referenciado en el changelog debe coincidir con el archivo correspondiente.

> **Componentes incorporados en v2.0 sin RFC explícito registrado:** Number Input (§8.5b), Tag Input (§8.5c), Combobox (§8.6b), Banner (§8.13b), Spinner (§8.22b), Accordion (§8.22c), List (§8.28b), Timeline (§8.31.6), Date picker (§8.26d). Estos componentes se ratificaron al publicar v2.0. Para cambios futuros a cualquiera de ellos sí aplica el proceso RFC.

#### Cuándo se abre un RFC

- Se necesita un componente que no existe en el catálogo y que será usado en más de un proyecto.
- Se necesita una variante nueva de un componente existente que altera su anatomía base.
- Se quiere deprecar un componente existente.

> Si el componente solo aplica a un proyecto específico, se implementa localmente sin RFC. Solo cuando se confirma reutilización en al menos dos proyectos se eleva al sistema.

#### Plantilla de RFC

```markdown
## RFC-[número]: [Nombre del componente]

**Solicitante:** [nombre] — [equipo]
**Fecha:** DD/MM/AAAA
**Estado:** Propuesto | En revisión | Aprobado | Rechazado | Diferido

### Problema que resuelve
Descripción del problema de UX o de reutilización que justifica el componente.

### Propuesta
Descripción del componente propuesto.

### Anatomía
Diagrama ASCII o descripción de las partes del componente.

### Variantes y estados
Lista de variantes y estados que debe soportar.

### Tokens que usa
Lista de tokens del sistema que consume (sin valores hardcodeados).

### Proyectos que lo necesitan
- [ ] Proyecto A
- [ ] Proyecto B

### Alternativas consideradas
Qué otros componentes existentes se evaluaron y por qué no aplican.

### Notas de implementación
Consideraciones técnicas para web o React Native.

### Snippet de referencia (boceto)
Código o pseudocódigo que ilustra el uso esperado.
```

#### Flujo de aprobación

```
Desarrollador / Diseñador
        ↓
  Abre RFC en [repositorio/canal definido por TI]
        ↓
  Revisión por TI (máx. 5 días hábiles)
        ↓
  Si no hay respuesta en 5 días hábiles → RFC queda en estado `Diferido`
  automáticamente. No hay aprobación tácita. El solicitante debe re-agendar.
        ↓
  ¿Aprobado?
    ├── Sí → Se agrega al backlog del design system con prioridad
    ├── Diferido → Se re-evalúa en el siguiente ciclo (30 días)
    └── Rechazado → Se documenta la razón y se propone alternativa
        ↓
  Implementación de referencia (snippet + spec)
        ↓
  Actualización de la guía (versión MINOR)
        ↓
  Notificación a equipos
```

#### Estados de un RFC

| Estado | Significado |
|---|---|
| `Propuesto` | Recién creado, pendiente de revisión |
| `En revisión` | TI está evaluando |
| `Aprobado` | Entra al backlog del design system |
| `Rechazado` | No procede — se documenta alternativa existente |
| `Diferido` | Válido pero sin prioridad en este ciclo |
| `Implementado` | Está en la guía y disponible para uso |

---

### 12.3 Formato de changelog

El changelog vive junto a esta guía y se actualiza con cada versión. Una entrada por versión, en orden cronológico descendente.

#### Plantilla de entrada

> **Nota:** el ejemplo a continuación es ficticio e ilustra el formato. Los componentes Date picker, Combobox, etc. ya pertenecen a v2.0 — no aparecerán como "agregado" en v2.1.

```markdown
## [v2.1.0] — 2026-04-14   ← versión futura hipotética

### Agregado
- Componente `Skeleton de tabla` con prop `rows` configurable (RFC-012)
- Token `motion.duration.micro` (30ms) para micro-interacciones de estado
- Patrón de navegación para apps con más de 5 secciones principales

### Modificado
- `shadow.sm` — ajuste de opacidad de 0.08 a 0.06 para reducir agresividad en dark mode
- `Tabla de datos` — se agrega regla de filtros persistentes en URL

### Corregido
- `status.success` — valor corregido de #A5D642 a #3D9A00 para cumplir WCAG AA
- Typo en la especificación del componente `Badge`

### Deprecado
- Ninguno en esta versión

### Eliminado
- Ninguno en esta versión

### Migración requerida
- Si usabas `status.success: #A5D642` hardcodeado, actualizar al token `var(--fk-global-status-success)`
```

#### Reglas del changelog
- Toda entrada tiene fecha absoluta (no relativa).
- La sección "Migración requerida" solo aparece en cambios `MAJOR` o cuando un `MINOR` cambia el valor de un token existente.
- No eliminar entradas antiguas — el historial es permanente.
- El número de RFC se referencia en "Agregado" cuando aplica.

---

### 12.4 Proceso para nuevos temas (sub-marcas)

Agregar una nueva fruta al sistema requiere definir **todos** los tokens del siguiente checklist antes de ser considerado válido:

```markdown
## Checklist para nuevo tema: [nombre]

### Identidad
- [ ] Nombre del tema (en minúsculas, sin espacios)
- [ ] Personalidad en una oración
- [ ] Caso de uso recomendado
- [ ] Justificación de por qué no aplica ningún tema existente

### Tokens requeridos (light + dark)
- [ ] theme.primary
- [ ] theme.primary.hover
- [ ] theme.primary.active
- [ ] theme.primary.soft
- [ ] theme.secondary
- [ ] theme.accent
- [ ] theme.onPrimary
- [ ] theme.surfaceTint
- [ ] theme.borderTint

### Validación de contraste
- [ ] theme.primary sobre surface.default ≥ 3:1 (texto grande) ✓
- [ ] theme.onPrimary sobre theme.primary ≥ 4.5:1 ✓
- [ ] theme.primary sobre theme.primary.soft ≥ 4.5:1 ✓
- [ ] theme.on-accent sobre theme.accent ≥ 4.5:1 (o ≥ 3:1 si solo texto bold ≥ 14px) ✓
- [ ] **theme.accent NO tiene contraste suficiente sobre theme.primary** — documentar esta combinación como prohibida en el anti-pattern del tema (ver §11.1) ✓

### Implementación
- [ ] Agregado a tokens JSON (sección 13.1)
- [ ] Agregado a CSS custom properties (sección 13.2)
- [ ] Agregado a themes.ts React Native (sección 13.3)
- [ ] Agregado a Angular data-theme (sección 13.2)
- [ ] Agregado a tailwind.config.ts si aplica (sección 13.5)
- [ ] Entrada en changelog
```

---

### 12.5 Manejo de excepciones visuales

Cuando un proyecto necesita desviarse de la guía en un componente específico (no en toda la app):

1. **Documentar la excepción** en el código con un comentario:
   ```css
   /* DS-EXCEPTION: Radio aumentado a 20px en este input
      Razón: el diseño del módulo X requiere coherencia con el card padre
      Aprobado por: TI — 2026-04-14
      Issue: RFC-007 */
   ```

2. **Registrar en `DESIGN_EXCEPTIONS.md`** del repositorio del proyecto (no del design system). Este archivo centraliza todas las excepciones activas del proyecto con el mismo formato del comentario. Facilita la revisión a 90 días sin leer todo el código.

3. **Registrar en el changelog** de la guía como nota en la versión `PATCH` siguiente, si la excepción tiene impacto en más de un proyecto o sugiere una revisión futura de la spec.

3. **Revisar en 90 días**: si la excepción se vuelve patrón recurrente, elevarla como RFC para incorporarla al sistema.

**Excepciones no permitidas:**
- Usar colores fuera del sistema de tokens (ni siquiera como variable local).
- Usar un tamaño de control menor a `control.sm` (36px) en web desktop.
- Combinar dos temas de fruta en la misma vista.
- Modificar tokens base para "adaptar" el sistema a un proyecto.

---

### 12.6 Estructura de carpetas recomendada por stack

Una estructura consistente reduce el tiempo de onboarding y facilita la adopción del sistema entre proyectos.

#### React / Next.js

```
src/
├── styles/
│   ├── tokens.css          ← Custom properties del sistema (fuente de verdad)
│   ├── globals.css         ← Reset, body, tipografía base
│   ├── layout.css          ← Clases utilitarias de layout (.fk-container, .fk-grid)
│   └── themes/
│       ├── arandano.css    ← [data-fk-theme="arandano"] { ... }
│       ├── fresa.css
│       └── ...
├── components/
│   ├── ui/                 ← Componentes del design system (Button, Input, Card...)
│   │   ├── Button/
│   │   │   ├── Button.tsx
│   │   │   ├── Button.module.css   ← solo si no usa Tailwind
│   │   │   └── index.ts
│   │   └── ...
│   └── features/           ← Componentes de dominio (VisitaCard, KPIPanel...)
├── hooks/
│   ├── useTheme.ts
│   └── useLayout.ts
└── app/ (o pages/)
```

#### Angular

```
src/
├── styles/
│   ├── _tokens.scss            ← Variables SCSS + aliases
│   ├── _material-overrides.scss
│   ├── _layout.scss
│   └── styles.scss             ← Punto de entrada de estilos
├── app/
│   ├── core/
│   │   └── theme/
│   │       ├── theme.service.ts
│   │       ├── theme.directive.ts
│   │       └── theme.types.ts
│   ├── shared/
│   │   └── ui/                 ← Componentes del design system
│   │       ├── button/
│   │       ├── input/
│   │       ├── card/
│   │       └── ...
│   └── features/               ← Módulos de dominio
```

#### React Native / Expo

```
src/
├── theme/
│   ├── tokens.ts               ← baseTokens + baseTokensDark
│   ├── themes.ts               ← Objeto con los 7 temas
│   ├── ThemeContext.tsx         ← ThemeProvider + useTheme
│   └── useLayout.ts            ← useWindowDimensions wrapper
├── components/
│   ├── ui/                     ← Componentes del design system
│   │   ├── PrimaryButton.tsx
│   │   ├── Input.tsx
│   │   ├── Card.tsx
│   │   └── ...
│   └── features/               ← Componentes de dominio
├── screens/
│   ├── Dashboard/
│   ├── Visitas/
│   └── ...
└── navigation/
    ├── RootNavigator.tsx
    ├── TabNavigator.tsx
    └── ...
```

**Reglas de nomenclatura:**
- Los componentes del design system se prefijan con `fk-` en CSS/SCSS (`.fk-button`, `.fk-card`).
- En React / Angular no se usa prefijo en el nombre del componente — la carpeta `ui/` establece el contexto.
- Los archivos de tokens nunca importan código de negocio — solo definen valores.

---

### 12.7 Tokens ejecutables — `@freshkampo/tokens`

Los tokens se definen **una sola vez** en JSON y un build propio (`build-tokens.mjs`, sin
dependencias externas) genera automáticamente las salidas para CSS, SCSS, JS/TS y JSON. Esta
sección documenta el paquete real — implementado y en uso, no un plan. El detalle de consumo por
stack vive en [`packages/tokens/README.md`](packages/tokens/README.md); aquí se documenta la
estructura de origen para quien necesite agregar o editar un token.

#### Estructura de archivos de tokens

```
packages/tokens/
├── tokens/
│   ├── base/
│   │   ├── color.json          ← colores base (background, surface, text, border, status)
│   │   ├── scale.json          ← espaciado, radios, alturas de control, z-index
│   │   ├── shadow.json
│   │   ├── motion.json
│   │   └── typography.json
│   └── themes/
│       ├── arandano.json       ← default
│       ├── fresa.json
│       ├── aguacate.json
│       ├── esparrago.json
│       ├── higo.json
│       ├── frambuesa.json
│       └── zarzamora.json
├── build-tokens.mjs             ← script de build (`npm run build` en el paquete)
└── build/                       ← Salidas generadas (no editar manualmente)
    ├── css/tokens.css           ← custom properties base + dark mode
    ├── css/themes.css           ← `[data-fk-theme="..."]` por sub-marca
    ├── scss/_tokens.scss        ← variables SCSS (Angular)
    ├── ts/tokens.js (+.d.ts)    ← `resolveTokens()` (React Native / Expo)
    └── json/tokens.json         ← referencia plana / debugging
```

No hay salida Dart — el DS no da soporte a Flutter (ver §1 Propósito y alcance).

#### Ejemplo de token en JSON

Cada hoja es un string (mismo valor en light y dark) o un objeto `{ light, dark }` cuando el
token cambia entre modos:

```json
// tokens/base/color.json
{
  "color": {
    "background": {
      "default": { "light": "#F9FAFA", "dark": "#111827", "description": "Fondo principal de la app" }
    },
    "status": {
      "success": { "light": "#3D9A00", "dark": "#4ABA00" },
      "warning": { "light": "#D97706", "dark": "#F59E0B" }
    }
  }
}
```

```json
// tokens/themes/arandano.json
{
  "name": "arandano",
  "label": "Arándano",
  "default": true,
  "usage": "Producto core, dashboards y módulos transversales.",
  "theme": {
    "primary":        { "light": "#296199", "dark": "#77A6D1" },
    "primary-hover":  { "light": "#245887", "dark": "#8FB8D9" },
    "primary-active": { "light": "#1F4D7A", "dark": "#296199" },
    "primary-soft":   { "light": "#EEF4F8", "dark": "#243041" },
    "secondary":      { "light": "#3677A8", "dark": "#3677A8" },
    "accent":         { "light": "#6741C6", "dark": "#6741C6" },
    "on-primary":     { "light": "#FFFFFF", "dark": "#111827" },
    "on-accent":      { "light": "#FFFFFF", "dark": "#FFFFFF" },
    "surface-tint":   { "light": "#F4F8FB", "dark": "#1F2937" },
    "border-tint":    { "light": "#DCE6EE", "dark": "#334155" }
  }
}
```

#### Flujo de trabajo

```
Editar JSON en packages/tokens/tokens/
        ↓
  npm run build:tokens   (desde la raíz del monorepo)
        ↓
  build-tokens.mjs genera:
    build/css/tokens.css        → Angular / Next.js (custom properties + dark mode)
    build/css/themes.css        → Angular / Next.js ([data-fk-theme="..."])
    build/scss/_tokens.scss     → Angular (variables SCSS)
    build/ts/tokens.js (+.d.ts) → React Native / Expo (resolveTokens())
    build/json/tokens.json      → referencia / debugging
        ↓
  Commit de los archivos build/ junto al cambio de tokens
```

**Regla:** los archivos en `build/` son generados — nunca se editan manualmente. Cualquier cambio
de valor va en los `.json` de origen. Ver §1 de `RUNBOOK_ADOPCION.md` para el estado de esta fase
y §7 de ese mismo runbook para la migración incremental de un proyecto ya existente.

---

## 13. Anexos técnicos

### 13.1 Esquema JSON de tokens (completo)

```json
{
  "brand": "freshkampo",
  "version": "2.0",
  "theme": {
    "name": "arandano"
  },
  "color": {
    "background": {
      "default": "#F9FAFA",
      "subtle": "#F3F4F6"
    },
    "surface": {
      "default": "#FFFFFF",
      "elevated": "#FFFFFF",
      "carton": "#D4BC9D",
      "overlay": "rgba(0,0,0,0.40)"
    },
    "text": {
      "primary": "#1F2937",
      "secondary": "#4B5563",
      "disabled": "#9CA3AF",
      "inverse": "#FFFFFF"
    },
    "border": {
      "subtle": "#E5E7EB",
      "default": "#D0D5DD",
      "strong": "#9CA3AF",
      "focus": "uses theme.primary"
    },
    "status": {
      "success":      { "light": "#3D9A00", "dark": "#4ABA00" },
      "successSoft":  { "light": "#F0F9E8", "dark": "#1A2E12" },
      "warning":      { "light": "#D97706", "dark": "#F59E0B" },
      "warningSoft":  { "light": "#FFFBEB", "dark": "#2D2007" },
      "error":        { "light": "#CA4030", "dark": "#F26450" },
      "errorSoft":    { "light": "#FFF1EF", "dark": "#2E100C" },
      "info":         { "light": "#296199", "dark": "#5B9ECF" },
      "infoSoft":     { "light": "#EEF4F8", "dark": "#0F2133" }
    }
  },
  // onPrimary NO va en color.text — es un token de tema, no de base.
  // Cada tema define su propio onPrimary bajo themeTokens (ver abajo).
  // En código: usar siempre --fk-theme-on-primary / theme.onPrimary, nunca text.onPrimary.
  "themeTokens": {
    "light": {
      "primary": "#296199",
      "primaryHover": "#245887",
      "primaryActive": "#1F4D7A",
      "primarySoft": "#EEF4F8",
      "secondary": "#3677A8",
      "accent": "#6741C6",
      "onPrimary": "#FFFFFF",
      "surfaceTint": "#F4F8FB",
      "borderTint": "#DCE6EE"
    },
    "dark": {
      "primary": "#77A6D1",
      "primaryHover": "#8FB8D9",
      "primaryActive": "#296199",
      "primarySoft": "#243041",
      "onPrimary": "#111827",
      "surfaceTint": "#1F2937",
      "borderTint": "#334155"
    }
  },
  "space": {
    "1": 4, "2": 8, "3": 12, "4": 16,
    "5": 20, "6": 24, "8": 32, "10": 40,
    "12": 48, "16": 64, "20": 80
  },
  "radius": {
    "xs": 4, "sm": 8, "md": 12,
    "lg": 16, "xl": 20, "full": 9999
  },
  "control": {
    "sm": 36, "md": 44, "lg": 52
  },
  "shadow": {
    "none":  "none",
    "xs":    "0 1px 2px rgba(0,0,0,0.06)",
    "sm":    "0 1px 3px rgba(0,0,0,0.08), 0 1px 2px rgba(0,0,0,0.06)",
    "md":    "0 4px 6px rgba(0,0,0,0.07), 0 2px 4px rgba(0,0,0,0.06)",
    "lg":    "0 10px 15px rgba(0,0,0,0.08), 0 4px 6px rgba(0,0,0,0.05)",
    "xl":    "0 20px 25px rgba(0,0,0,0.10), 0 8px 10px rgba(0,0,0,0.06)",
    "inner": "inset 0 2px 4px rgba(0,0,0,0.06)"
  },
  "motion": {
    "duration": {
      "instant": "50ms",
      "fast": "100ms",
      "normal": "200ms",
      "slow": "300ms",
      "xslow": "400ms"
    },
    "easing": {
      "standard": "cubic-bezier(0.4, 0, 0.2, 1)",
      "decelerate": "cubic-bezier(0, 0, 0.2, 1)",
      "accelerate": "cubic-bezier(0.4, 0, 1, 1)",
      "spring": "cubic-bezier(0.34, 1.56, 0.64, 1)"
    }
  },
  "z": {
    "base": 0, "raised": 10, "dropdown": 100,
    "sticky": 200, "overlay": 300,
    "modal": 400, "toast": 500, "tooltip": 600
  }
}
```

### 13.2 CSS custom properties — Web / React / Angular / Next.js

```css
:root {
  /* Superficie y fondo */
  --fk-global-background-default: #F9FAFA;
  --fk-global-background-subtle: #F3F4F6;
  --fk-global-surface-default: #FFFFFF;
  --fk-global-surface-elevated: #FFFFFF;
  --fk-global-surface-carton: #D4BC9D;
  --fk-global-surface-overlay: rgba(0,0,0,0.40);

  /* Texto */
  --fk-global-text-primary: #1F2937;
  --fk-global-text-secondary: #4B5563; /* v2.1 — era #6B7280, fallaba 4.43:1 en surface-tint */
  --fk-global-text-disabled: #9CA3AF;
  --fk-global-text-inverse: #FFFFFF;

  /* Bordes */
  --fk-global-border-subtle: #E5E7EB;
  --fk-global-border-default: #D0D5DD;
  --fk-global-border-strong: #9CA3AF;
  --fk-global-border-focus: var(--fk-theme-primary, #296199);  /* fallback arándano si el tema no carga */

  /* Estado (light mode) */
  --fk-global-status-success: #3D9A00;
  --fk-global-status-success-soft: #F0F9E8;
  --fk-global-status-warning: #D97706;
  --fk-global-status-warning-soft: #FFFBEB;
  --fk-global-status-error: #CA4030;
  --fk-global-status-error-soft: #FFF1EF;
  --fk-global-status-info: #296199;
  --fk-global-status-info-soft: #EEF4F8;

  /* Espaciado */
  --fk-space-1: 4px;   --fk-space-2: 8px;   --fk-space-3: 12px;
  --fk-space-4: 16px;  --fk-space-5: 20px;  --fk-space-6: 24px;
  --fk-space-8: 32px;  --fk-space-10: 40px; --fk-space-12: 48px;
  --fk-space-16: 64px; --fk-space-20: 80px;

  /* Radios */
  --fk-radius-xs: 4px;   --fk-radius-sm: 8px;   --fk-radius-md: 12px;
  --fk-radius-lg: 16px;  --fk-radius-xl: 20px;  --fk-radius-full: 9999px;

  /* Controles */
  --fk-control-sm: 36px;  --fk-control-md: 44px;  --fk-control-lg: 52px;

  /* Sombras */
  --fk-shadow-none: none;
  --fk-shadow-xs: 0 1px 2px rgba(0,0,0,0.06);
  --fk-shadow-sm: 0 1px 3px rgba(0,0,0,0.08), 0 1px 2px rgba(0,0,0,0.06);
  --fk-shadow-md: 0 4px 6px rgba(0,0,0,0.07), 0 2px 4px rgba(0,0,0,0.06);
  --fk-shadow-lg: 0 10px 15px rgba(0,0,0,0.08), 0 4px 6px rgba(0,0,0,0.05);
  --fk-shadow-xl: 0 20px 25px rgba(0,0,0,0.10), 0 8px 10px rgba(0,0,0,0.06);
  --fk-shadow-inner: inset 0 2px 4px rgba(0,0,0,0.06);

  /* Tipografía — roles semánticos (ver §5 para escala completa) */
  --fk-text-display:    32px; --leading-display:    38px;
  --fk-text-h1:         28px; --leading-h1:         34px;
  --fk-text-h2:         24px; --leading-h2:         30px;
  --fk-text-h3:         20px; --leading-h3:         26px;
  --fk-text-h4:         18px; --leading-h4:         24px;
  --fk-text-body:       16px; --leading-body:       24px;
  --fk-text-body-sm:    14px; --leading-body-sm:    20px;
  --fk-text-label:      14px; --leading-label:      18px;
  --fk-text-caption:    12px; --leading-caption:    16px;
  --fk-text-overline:   11px; --leading-overline:   14px;
  --fk-text-code:       13px; --leading-code:       20px;
  /* Escala mobile (< 768px) — se aplica con media query */
  --fk-text-display-mobile: 26px;
  --fk-text-h1-mobile:      22px;
  --fk-text-h2-mobile:      20px;
  --fk-text-h3-mobile:      18px;
  --fk-text-h4-mobile:      16px;

  /* Familia tipográfica */
  --font-sans: 'Inter', system-ui, 'Segoe UI', sans-serif;
  --font-mono: 'JetBrains Mono', 'Roboto Mono', 'SF Mono', monospace;

  /* Movimiento */
  --fk-motion-duration-instant: 50ms;
  --fk-motion-duration-fast: 100ms;
  --fk-motion-duration-normal: 200ms;
  --fk-motion-duration-slow: 300ms;
  --fk-motion-duration-xslow: 400ms;
  --fk-motion-easing-standard: cubic-bezier(0.4, 0, 0.2, 1);
  --fk-motion-easing-decelerate: cubic-bezier(0, 0, 0.2, 1);
  --fk-motion-easing-accelerate: cubic-bezier(0.4, 0, 1, 1);
  --fk-motion-easing-spring: cubic-bezier(0.34, 1.56, 0.64, 1);

  /* Z-index */
  --fk-z-base: 0;      --fk-z-raised: 10;    --fk-z-dropdown: 100;
  --fk-z-sticky: 200;  --fk-z-overlay: 300;  --fk-z-modal: 400;
  --fk-z-toast: 500;   --fk-z-tooltip: 600;
}

/* Dark mode */
[data-mode="dark"] {
  /* Fondos */
  --fk-global-background-default: #111827;
  --fk-global-background-subtle: #0D1117;
  /* Superficies */
  --fk-global-surface-default: #18212F;
  --fk-global-surface-elevated: #1F2937;
  --fk-global-surface-carton: #3D2F1F;
  --fk-global-surface-overlay: rgba(0,0,0,0.60);
  /* Texto */
  --fk-global-text-primary: #F8FAFC;
  --fk-global-text-secondary: #CBD5E1;
  --fk-global-text-disabled: #4B5563;
  /* Bordes */
  --fk-global-border-subtle: #334155;
  --fk-global-border-default: #475569;
  --fk-global-border-strong: #64748B;
  /* Estado — colores ajustados para contraste ≥ 4.5:1 sobre surface.default dark (#18212F) */
  --fk-global-status-success: #4ABA00;
  --fk-global-status-success-soft: #1A2E12;
  --fk-global-status-warning: #F59E0B;
  --fk-global-status-warning-soft: #2D2007;
  --fk-global-status-error: #F26450;
  --fk-global-status-error-soft: #2E100C;
  --fk-global-status-info: #5B9ECF;
  --fk-global-status-info-soft: #0F2133;
}

/* Tipografía responsive — mobile-first */
@media (max-width: 767px) {
  :root {
    --fk-text-display: var(--fk-text-display-mobile);
    --fk-text-h1:      var(--fk-text-h1-mobile);
    --fk-text-h2:      var(--fk-text-h2-mobile);
    --fk-text-h3:      var(--fk-text-h3-mobile);
    --fk-text-h4:      var(--fk-text-h4-mobile);
  }
}

/* Activación de tema — fallbacks en :root para SSR / JS desactivado */
/* Cada [data-theme] sobreescribe estos valores con los del tema activo.  */
:root {
  --fk-theme-on-primary: #FFFFFF;              /* fallback arándano light */
  --fk-theme-on-accent: #111827;              /* fallback seguro (oscuro sobre acento) */
  --fk-theme-primary-glow: rgba(41, 97, 153, 0.12); /* fallback arándano */
}

[data-fk-theme="arandano"] {
  --fk-theme-primary: #296199;
  --fk-theme-primary-hover: #245887;
  --fk-theme-primary-active: #1F4D7A;
  --fk-theme-primary-soft: #EEF4F8;
  --fk-theme-primary-glow: rgba(41, 97, 153, 0.12);
  --fk-theme-secondary: #3677A8;
  --fk-theme-accent: #6741C6;
  --fk-theme-on-primary: #FFFFFF;
  --fk-theme-on-accent: #FFFFFF;   /* #6741C6 oscuro → blanco 6.67:1 ✅ */
  --fk-theme-surface-tint: #F4F8FB;
  --fk-theme-border-tint: #DCE6EE;
}
[data-mode="dark"][data-fk-theme="arandano"],
[data-fk-theme="arandano"] [data-mode="dark"] {
  --fk-theme-primary: #77A6D1;
  --fk-theme-primary-hover: #8FB8D9;
  --fk-theme-primary-active: #296199;
  --fk-theme-primary-soft: #243041;
  --fk-theme-on-primary: #111827;  /* blanco fallaría 2.57:1 */
}

[data-fk-theme="fresa"] {
  /* primary ajustado #CA4030→#C83F30 para WCAG en primary.soft */
  --fk-theme-primary: #C83F30;
  --fk-theme-primary-hover: #B4392B;
  --fk-theme-primary-active: #A83528;
  --fk-theme-primary-soft: #FCF1EF;
  --fk-theme-primary-glow: rgba(200, 63, 48, 0.12);
  --fk-theme-secondary: #E87C63;
  --fk-theme-accent: #D74B36;
  --fk-theme-on-primary: #FFFFFF;
  --fk-theme-on-accent: #FFFFFF;   /* #D74B36 → blanco 4.24:1 ⚠️ WCAG WARN: solo texto bold ≥14px. Para cuerpo pequeño usar bg-theme-primary-soft. */
  --fk-theme-surface-tint: #FFF7F6;
  --fk-theme-border-tint: #F3D7D1;
}
[data-mode="dark"][data-fk-theme="fresa"],
[data-fk-theme="fresa"] [data-mode="dark"] {
  --fk-theme-primary: #F2A192;
  --fk-theme-primary-hover: #F5B0A3;
  --fk-theme-primary-active: #C83F30;
  --fk-theme-primary-soft: #243041;
  --fk-theme-on-primary: #111827;
}

[data-fk-theme="aguacate"] {
  --fk-theme-primary: #51583C;
  --fk-theme-primary-hover: #495037;
  --fk-theme-primary-active: #3F4630;
  --fk-theme-primary-soft: #F7F8F1;
  --fk-theme-primary-glow: rgba(81, 88, 60, 0.12);
  --fk-theme-secondary: #9BB548;
  --fk-theme-accent: #F5E981;
  --fk-theme-on-primary: #FFFFFF;
  --fk-theme-on-accent: #111827;   /* #F5E981 brillante → oscuro 14.24:1 ✅ */
  --fk-theme-surface-tint: #FBFBF7;
  --fk-theme-border-tint: #E5E7D8;
}
[data-mode="dark"][data-fk-theme="aguacate"],
[data-fk-theme="aguacate"] [data-mode="dark"] {
  --fk-theme-primary: #B8C78B;
  --fk-theme-primary-hover: #C5D29B;
  --fk-theme-primary-active: #51583C;
  --fk-theme-primary-soft: #243041;
  --fk-theme-on-primary: #111827;
}

[data-fk-theme="esparrago"] {
  /* primary ajustado #789A3F→#607B32 para WCAG en fondos blancos */
  --fk-theme-primary: #607B32;
  --fk-theme-primary-hover: #566F2D;
  --fk-theme-primary-active: #4F6529;
  --fk-theme-primary-soft: #F6F9EE;
  --fk-theme-primary-glow: rgba(96, 123, 50, 0.12);
  --fk-theme-secondary: #9AC356;
  --fk-theme-accent: #D7DD50;
  --fk-theme-on-primary: #FFFFFF;
  --fk-theme-on-accent: #111827;   /* #D7DD50 lima → oscuro 12.12:1 ✅ */
  --fk-theme-surface-tint: #FCFDF8;
  --fk-theme-border-tint: #E4EACF;
}
[data-mode="dark"][data-fk-theme="esparrago"],
[data-fk-theme="esparrago"] [data-mode="dark"] {
  --fk-theme-primary: #BFD98A;
  --fk-theme-primary-hover: #CCE39A;
  --fk-theme-primary-active: #607B32;
  --fk-theme-primary-soft: #243041;
  --fk-theme-on-primary: #111827;
}

[data-fk-theme="higo"] {
  --fk-theme-primary: #68407B;
  --fk-theme-primary-hover: #5D396E;
  --fk-theme-primary-active: #532E64;
  --fk-theme-primary-soft: #F4EEF7;
  --fk-theme-primary-glow: rgba(104, 64, 123, 0.12);
  --fk-theme-secondary: #8F5CA4;
  --fk-theme-accent: #D4BC9D;
  --fk-theme-on-primary: #FFFFFF;
  --fk-theme-on-accent: #111827;   /* #D4BC9D beige → oscuro 9.70:1 ✅ */
  --fk-theme-surface-tint: #FBF8FC;
  --fk-theme-border-tint: #E8DDEE;
}
[data-mode="dark"][data-fk-theme="higo"],
[data-fk-theme="higo"] [data-mode="dark"] {
  --fk-theme-primary: #C59ED6;
  --fk-theme-primary-hover: #D0AFE0;
  --fk-theme-primary-active: #68407B;
  --fk-theme-primary-soft: #243041;
  --fk-theme-on-primary: #111827;
}

[data-fk-theme="frambuesa"] {
  /* primary ajustado #CB476B→#BD4264 para WCAG en bg.default y primary.soft */
  --fk-theme-primary: #BD4264;
  --fk-theme-primary-hover: #AA3B5A;
  --fk-theme-primary-active: #A33956;
  --fk-theme-primary-soft: #FBEFF3;
  --fk-theme-primary-glow: rgba(189, 66, 100, 0.12);
  --fk-theme-secondary: #DF708F;
  --fk-theme-accent: #E2899D;
  --fk-theme-on-primary: #FFFFFF;
  --fk-theme-on-accent: #111827;   /* #E2899D rosa pálido → oscuro 7.01:1 ✅ */
  --fk-theme-surface-tint: #FFF7F9;
  --fk-theme-border-tint: #F2D6DE;
}
[data-mode="dark"][data-fk-theme="frambuesa"],
[data-fk-theme="frambuesa"] [data-mode="dark"] {
  --fk-theme-primary: #F2A7BC;
  --fk-theme-primary-hover: #F5B8C8;
  --fk-theme-primary-active: #BD4264;
  --fk-theme-primary-soft: #243041;
  --fk-theme-on-primary: #111827;
}

[data-fk-theme="zarzamora"] {
  /* primary ajustado #7C65AB→#7862A6 para WCAG en primary.soft */
  --fk-theme-primary: #7862A6;
  --fk-theme-primary-hover: #6B5794;
  --fk-theme-primary-active: #5F4D83;
  --fk-theme-primary-soft: #F3F0F8;
  --fk-theme-primary-glow: rgba(120, 98, 166, 0.12);
  --fk-theme-secondary: #9889BC;
  --fk-theme-accent: #D4BC9D;
  --fk-theme-on-primary: #FFFFFF;
  --fk-theme-on-accent: #111827;   /* #D4BC9D beige → oscuro 9.70:1 ✅ */
  --fk-theme-surface-tint: #F8F5FC;
  --fk-theme-border-tint: #E8DDEE;
}
[data-mode="dark"][data-fk-theme="zarzamora"],
[data-fk-theme="zarzamora"] [data-mode="dark"] {
  --fk-theme-primary: #B8A7D9;
  --fk-theme-primary-hover: #C4B6E3;
  --fk-theme-primary-active: #7862A6;
  --fk-theme-primary-soft: #243041;
  --fk-theme-on-primary: #111827;
}

/* Movimiento reducido */
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

### 13.3 React Native / Expo — implementación completa

#### Tokens base (`src/theme/tokens.ts`)

```typescript
// IMPORTANTE: todos los valores numéricos aquí son puntos de densidad (dp/pt),
// NO píxeles CSS. React Native no usa 'px'. StyleSheet los interpreta en dp.
// En CSS web el equivalente es --fk-control-md: 44px; aquí es control.md = 44 (sin unidad).
export const baseTokens = {
  color: {
    background: { default: '#F9FAFA' },
    surface: {
      default: '#FFFFFF',
      elevated: '#FFFFFF',
      carton: '#D4BC9D',
      overlay: 'rgba(0,0,0,0.40)',
    },
    text: {
      primary: '#1F2937',
      secondary: '#4B5563',  // v2.1 — era #6B7280, fallaba contraste en surface-tint
      disabled: '#9CA3AF',
      inverse: '#FFFFFF',
    },
    border: { subtle: '#E5E7EB', default: '#D0D5DD' },
    status: {
      success: '#3D9A00',     successSoft: '#F0F9E8',
      warning: '#D97706',     warningSoft: '#FFFBEB',
      error: '#CA4030',       errorSoft: '#FFF1EF',
      info: '#296199',        infoSoft: '#EEF4F8',
    },
  },
  space: { 1:4, 2:8, 3:12, 4:16, 5:20, 6:24, 8:32, 10:40, 12:48, 16:64 } as const,
  radius: { xs:4, sm:8, md:12, lg:16, xl:20, full:9999 } as const,
  control: { sm:36, md:44, lg:52 } as const,
  // React Native usa Easing de Animated, no cubic-bezier
  motion: {
    duration: { instant:50, fast:100, normal:200, slow:300, xslow:400 } as const,
  },
} as const;

export const baseTokensDark = {
  ...baseTokens,
  color: {
    ...baseTokens.color,
    background: { default: '#111827', subtle: '#0D1117' },
    surface: {
      default: '#18212F',
      elevated: '#1F2937',
      carton: '#3D2F1F',
      overlay: 'rgba(0,0,0,0.60)',
    },
    text: {
      primary: '#F8FAFC',
      secondary: '#CBD5E1',
      disabled: '#4B5563',
      inverse: '#1F2937',
    },
    border: { subtle: '#334155', default: '#475569' },
    // Status ajustados para dark mode — contraste ≥4.5:1 sobre surface.default dark (#18212F)
    status: {
      success: '#4ABA00',     successSoft: '#1A2E12',
      warning: '#F59E0B',     warningSoft: '#2D2007',
      error: '#F26450',       errorSoft: '#2E100C',
      info: '#5B9ECF',        infoSoft: '#0F2133',
    },
  },
} as const;
```

#### Temas por fruta (`src/theme/themes.ts`)

```typescript
// Todos los valores verificados WCAG AA (4.5:1) mínimo — ver sección 9 del sistema
export const themes = {
  arandano: {
    primary: '#296199',     primaryHover: '#245887',
    primaryActive: '#1F4D7A', primarySoft: '#EEF4F8',
    secondary: '#3677A8',   accent: '#6741C6',
    onPrimary: '#FFFFFF',   surfaceTint: '#F4F8FB',  borderTint: '#DCE6EE',
    primaryDark: '#77A6D1', primarySoftDark: '#243041', onPrimaryDark: '#111827',
  },
  fresa: {
    // primary ajustado #CA4030 → #C83F30 para WCAG en primary.soft
    primary: '#C83F30',     primaryHover: '#B4392B',
    primaryActive: '#A83528', primarySoft: '#FCF1EF',
    secondary: '#E87C63',   accent: '#D74B36',
    onPrimary: '#FFFFFF',   surfaceTint: '#FFF7F6',  borderTint: '#F3D7D1',
    primaryDark: '#F2A192', primarySoftDark: '#243041', onPrimaryDark: '#111827',
  },
  aguacate: {
    primary: '#51583C',     primaryHover: '#495037',
    primaryActive: '#3F4630', primarySoft: '#F7F8F1',
    secondary: '#9BB548',   accent: '#F5E981',
    onPrimary: '#FFFFFF',   surfaceTint: '#FBFBF7',  borderTint: '#E5E7D8',
    primaryDark: '#B8C78B', primarySoftDark: '#243041', onPrimaryDark: '#111827',
  },
  esparrago: {
    // primary ajustado #789A3F → #607B32 para WCAG en fondos blancos
    primary: '#607B32',     primaryHover: '#566F2D',
    primaryActive: '#4F6529', primarySoft: '#F6F9EE',
    secondary: '#9AC356',   accent: '#D7DD50',
    onPrimary: '#FFFFFF',   surfaceTint: '#FCFDF8',  borderTint: '#E4EACF',
    primaryDark: '#BFD98A', primarySoftDark: '#243041', onPrimaryDark: '#111827',
  },
  higo: {
    primary: '#68407B',     primaryHover: '#5D396E',
    primaryActive: '#532E64', primarySoft: '#F4EEF7',
    secondary: '#8F5CA4',   accent: '#D4BC9D',
    onPrimary: '#FFFFFF',   surfaceTint: '#FBF8FC',  borderTint: '#E8DDEE',
    primaryDark: '#C59ED6', primarySoftDark: '#243041', onPrimaryDark: '#111827',
  },
  frambuesa: {
    // primary ajustado #CB476B → #BD4264 para WCAG en bg.default y primary.soft
    primary: '#BD4264',     primaryHover: '#AA3B5A',
    primaryActive: '#A33956', primarySoft: '#FBEFF3',
    secondary: '#DF708F',   accent: '#E2899D',
    onPrimary: '#FFFFFF',   surfaceTint: '#FFF7F9',  borderTint: '#F2D6DE',
    primaryDark: '#F2A7BC', primarySoftDark: '#243041', onPrimaryDark: '#111827',
  },
  zarzamora: {
    // primary ajustado #7C65AB → #7862A6 para WCAG en primary.soft
    primary: '#7862A6',     primaryHover: '#6B5794',
    primaryActive: '#5F4D83', primarySoft: '#F3F0F8',
    secondary: '#9889BC',   accent: '#D4BC9D',
    onPrimary: '#FFFFFF',   surfaceTint: '#F8F5FC',  borderTint: '#E8DDEE',
    primaryDark: '#B8A7D9', primarySoftDark: '#243041', onPrimaryDark: '#111827',
  },
} as const;

export type ThemeName = keyof typeof themes;
export type FreshTheme = typeof themes[ThemeName];
```

#### ThemeContext y useTheme (`src/theme/ThemeContext.tsx`)

```typescript
import React, { createContext, useContext, useMemo, useState } from 'react';
import { useColorScheme } from 'react-native';
import { baseTokens, baseTokensDark } from './tokens';
import { themes, ThemeName, FreshTheme } from './themes';

interface ThemeContextValue {
  themeName: ThemeName;
  theme: FreshTheme;
  base: typeof baseTokens;
  isDark: boolean;
  setTheme: (name: ThemeName) => void;
  toggleMode: () => void;
}

const ThemeContext = createContext<ThemeContextValue | null>(null);

interface ThemeProviderProps {
  initialTheme?: ThemeName;
  children: React.ReactNode;
}

export function ThemeProvider({
  initialTheme = 'arandano',
  children,
}: ThemeProviderProps) {
  const systemScheme = useColorScheme();
  const [themeName, setThemeName] = useState<ThemeName>(initialTheme);
  const [modeOverride, setModeOverride] = useState<'light' | 'dark' | null>(null);

  const isDark = (modeOverride ?? systemScheme) === 'dark';

  const value = useMemo<ThemeContextValue>(() => ({
    themeName,
    theme: themes[themeName],
    base: isDark ? baseTokensDark : baseTokens,
    isDark,
    setTheme: setThemeName,
    toggleMode: () =>
      setModeOverride(prev =>
        prev === null ? (isDark ? 'light' : 'dark') : prev === 'dark' ? 'light' : 'dark'
      ),
  }), [themeName, isDark]);

  return (
    <ThemeContext.Provider value={value}>
      {children}
    </ThemeContext.Provider>
  );
}

export function useTheme(): ThemeContextValue {
  const ctx = useContext(ThemeContext);
  if (!ctx) throw new Error('useTheme must be used inside <ThemeProvider>');
  return ctx;
}
```

#### Uso en un componente (`components/PrimaryButton.tsx`)

```typescript
import { Pressable, Text, StyleSheet, ActivityIndicator } from 'react-native';
import { useTheme } from '../theme/ThemeContext';

interface Props {
  label: string;
  onPress: () => void;
  loading?: boolean;
  disabled?: boolean;
}

export function PrimaryButton({ label, onPress, loading, disabled }: Props) {
  const { theme, base } = useTheme();

  const styles = StyleSheet.create({
    button: {
      height: base.control.md,           // 44
      paddingHorizontal: base.space[5],  // 20
      borderRadius: base.radius.md,      // 12
      backgroundColor: theme.primary,
      justifyContent: 'center',
      alignItems: 'center',
      opacity: disabled ? 0.4 : 1,
    },
    label: {
      color: theme.onPrimary,
      fontSize: 14,
      fontWeight: '600',
      letterSpacing: 0.14,
    },
  });

  return (
    <Pressable
      style={({ pressed }) => [
        styles.button,
        pressed && { backgroundColor: theme.primaryHover },
      ]}
      onPress={onPress}
      disabled={disabled || loading}
      accessibilityRole="button"
      accessibilityLabel={label}
    >
      {loading
        ? <ActivityIndicator color={theme.onPrimary} />
        : <Text style={styles.label}>{label}</Text>
      }
    </Pressable>
  );
}
```

#### Responsive util (`src/theme/useLayout.ts`)

```typescript
import { useWindowDimensions } from 'react-native';

const breakpoints = { sm: 640, md: 768, lg: 1024, xl: 1280 } as const;

export function useLayout() {
  const { width } = useWindowDimensions();
  return {
    width,
    isMobile:  width < breakpoints.sm,
    isTablet:  width >= breakpoints.sm && width < breakpoints.lg,
    isDesktop: width >= breakpoints.lg,
    // Número de columnas de cards según ancho
    cardColumns:
      width >= breakpoints.lg ? 3 :
      width >= breakpoints.sm ? 2 : 1,
    // Padding de página
    pagePadding:
      width >= breakpoints.md ? 24 :
      width >= breakpoints.sm ? 20 : 16,
  };
}
```

#### Setup en `App.tsx`

```typescript
import { ThemeProvider } from './src/theme/ThemeContext';
import { SafeAreaProvider } from 'react-native-safe-area-context';

export default function App() {
  return (
    <SafeAreaProvider>
      <ThemeProvider initialTheme="arandano">
        {/* navegación y pantallas */}
      </ThemeProvider>
    </SafeAreaProvider>
  );
}
```

### 13.4 Angular — implementación completa

#### ThemeService (`src/app/core/theme/theme.service.ts`)

```typescript
import { Injectable, signal, computed, effect } from '@angular/core';
import { DOCUMENT } from '@angular/common';
import { inject } from '@angular/core';

export type ThemeName =
  'arandano' | 'fresa' | 'aguacate' | 'esparrago' |
  'frambuesa' | 'higo' | 'zarzamora';
export type ColorMode = 'light' | 'dark';

const STORAGE_THEME_KEY = 'fk-theme';
const STORAGE_MODE_KEY  = 'fk-mode';

@Injectable({ providedIn: 'root' })
export class ThemeService {
  private doc = inject(DOCUMENT);

  readonly themeName = signal<ThemeName>(
    (localStorage.getItem(STORAGE_THEME_KEY) as ThemeName) ?? 'arandano'
  );
  readonly colorMode = signal<ColorMode>(
    (localStorage.getItem(STORAGE_MODE_KEY) as ColorMode) ??
    (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light')
  );

  readonly isDark = computed(() => this.colorMode() === 'dark');

  constructor() {
    // Aplicar atributos al root cuando cambian las señales
    effect(() => {
      const root = this.doc.documentElement;
      root.setAttribute('data-theme', this.themeName());
      root.setAttribute('data-mode', this.colorMode());
      localStorage.setItem(STORAGE_THEME_KEY, this.themeName());
      localStorage.setItem(STORAGE_MODE_KEY, this.colorMode());
    });
  }

  setTheme(theme: ThemeName): void {
    this.themeName.set(theme);
  }

  setMode(mode: ColorMode): void {
    this.colorMode.set(mode);
  }

  toggleMode(): void {
    this.colorMode.update(m => m === 'light' ? 'dark' : 'light');
  }
}
```

#### Directiva de tema (`src/app/core/theme/theme.directive.ts`)

Útil para aplicar el tema a un contenedor específico sin afectar el root (ej: previews, modales temáticas).

```typescript
import { Directive, Input, ElementRef, OnChanges } from '@angular/core';
import { ThemeName, ColorMode } from './theme.service';

@Directive({
  selector: '[fkTheme]',
  standalone: true,
})
export class ThemeDirective implements OnChanges {
  @Input('fkTheme') theme!: ThemeName;
  @Input() fkMode: ColorMode = 'light';

  constructor(private el: ElementRef<HTMLElement>) {}

  ngOnChanges(): void {
    this.el.nativeElement.setAttribute('data-theme', this.theme);
    this.el.nativeElement.setAttribute('data-mode', this.fkMode);
  }
}
```

#### Instalación de Tailwind CSS (`tailwind.config.ts`)

```bash
npm install -D tailwindcss @tailwindcss/forms postcss autoprefixer
npx tailwindcss init -p
```

```typescript
// tailwind.config.ts
import type { Config } from 'tailwindcss';

export default {
  content: ['./src/**/*.{html,ts}'],
  darkMode: ['class', '[data-mode="dark"]'], // usa data-mode del ThemeService
  theme: {
    extend: {
      colors: {
        // ── Superficie y fondo ──────────────────────────────────
        bg: {
          default:  'var(--fk-global-background-default)',
          subtle:   'var(--fk-global-background-subtle)',
        },
        surface: {
          DEFAULT:  'var(--fk-global-surface-default)',
          elevated: 'var(--fk-global-surface-elevated)',
          overlay:  'var(--fk-global-surface-overlay)',
        },
        // ── Texto ───────────────────────────────────────────────
        text: {
          primary:   'var(--fk-global-text-primary)',
          secondary: 'var(--fk-global-text-secondary)',
          disabled:  'var(--fk-global-text-disabled)',
          inverse:   'var(--fk-global-text-inverse)',
          'on-primary': 'var(--fk-theme-on-primary)',
        },
        // ── Bordes ──────────────────────────────────────────────
        border: {
          subtle:  'var(--fk-global-border-subtle)',
          DEFAULT: 'var(--fk-global-border-default)',
          strong:  'var(--fk-global-border-strong)',
          focus:   'var(--fk-global-border-focus)',
        },
        // ── Estado semántico ────────────────────────────────────
        success: {
          DEFAULT: 'var(--fk-global-status-success)',
          soft:    'var(--fk-global-status-success-soft)',
        },
        warning: {
          DEFAULT: 'var(--fk-global-status-warning)',
          soft:    'var(--fk-global-status-warning-soft)',
        },
        error: {
          DEFAULT: 'var(--fk-global-status-error)',
          soft:    'var(--fk-global-status-error-soft)',
        },
        info: {
          DEFAULT: 'var(--fk-global-status-info)',
          soft:    'var(--fk-global-status-info-soft)',
        },
        // ── Tema activo (fruta) ──────────────────────────────────
        theme: {
          primary:       'var(--fk-theme-primary)',
          'primary-hover':  'var(--fk-theme-primary-hover)',
          'primary-active': 'var(--fk-theme-primary-active)',
          'primary-soft':   'var(--fk-theme-primary-soft)',
          secondary:     'var(--fk-theme-secondary)',
          accent:        'var(--fk-theme-accent)',
          'on-primary':  'var(--fk-theme-on-primary)',
          'on-accent':   'var(--fk-theme-on-accent)',
          'surface-tint':'var(--fk-theme-surface-tint)',
          'border-tint': 'var(--fk-theme-border-tint)',
        },
      },
      spacing: {
        'space-1':  'var(--fk-space-1)',
        'space-2':  'var(--fk-space-2)',
        'space-3':  'var(--fk-space-3)',
        'space-4':  'var(--fk-space-4)',
        'space-5':  'var(--fk-space-5)',
        'space-6':  'var(--fk-space-6)',
        'space-8':  'var(--fk-space-8)',
        'space-10': 'var(--fk-space-10)',
        'space-12': 'var(--fk-space-12)',
        'space-16': 'var(--fk-space-16)',
        'space-20': 'var(--fk-space-20)',
      },
      borderRadius: {
        xs:   'var(--fk-radius-xs)',
        sm:   'var(--fk-radius-sm)',
        md:   'var(--fk-radius-md)',
        lg:   'var(--fk-radius-lg)',
        xl:   'var(--fk-radius-xl)',
        full: 'var(--fk-radius-full)',
      },
      boxShadow: {
        sm:   'var(--fk-shadow-sm)',
        md:   'var(--fk-shadow-md)',
        lg:   'var(--fk-shadow-lg)',
        xl:   'var(--fk-shadow-xl)',
        inner:'var(--fk-shadow-inner)',
      },
      height: {
        'control-sm': 'var(--fk-control-sm)',
        'control-md': 'var(--fk-control-md)',
        'control-lg': 'var(--fk-control-lg)',
      },
      minHeight: {
        'control-sm': 'var(--fk-control-sm)',
        'control-md': 'var(--fk-control-md)',
        'control-lg': 'var(--fk-control-lg)',
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      fontSize: {
        'display-lg': ['var(--fk-text-display-lg)', { lineHeight: 'var(--leading-display-lg)' }],
        'display-sm': ['var(--fk-text-display-sm)', { lineHeight: 'var(--leading-display-sm)' }],
        h1:           ['var(--fk-text-h1)', { lineHeight: 'var(--leading-h1)', fontWeight: '700' }],
        h2:           ['var(--fk-text-h2)', { lineHeight: 'var(--leading-h2)', fontWeight: '700' }],
        h3:           ['var(--fk-text-h3)', { lineHeight: 'var(--leading-h3)', fontWeight: '600' }],
        h4:           ['var(--fk-text-h4)', { lineHeight: 'var(--leading-h4)', fontWeight: '600' }],
        'body-lg':    ['var(--fk-text-body-lg)', { lineHeight: 'var(--leading-body-lg)' }],
        body:         ['var(--fk-text-body)', { lineHeight: 'var(--leading-body)' }],
        'body-sm':    ['var(--fk-text-body-sm)', { lineHeight: 'var(--leading-body-sm)' }],
        caption:      ['var(--fk-text-caption)', { lineHeight: 'var(--leading-caption)' }],
        overline:     ['var(--fk-text-overline)', { lineHeight: 'var(--leading-overline)', letterSpacing: '0.08em', textTransform: 'uppercase' }],
      },
      transitionDuration: {
        instant:  'var(--fk-motion-duration-instant)',
        fast:     'var(--fk-motion-duration-fast)',
        normal:   'var(--fk-motion-duration-normal)',
        slow:     'var(--fk-motion-duration-slow)',
        xslow:    'var(--fk-motion-duration-xslow)',
      },
      transitionTimingFunction: {
        standard:    'var(--fk-motion-easing-standard)',
        decelerate:  'var(--fk-motion-easing-decelerate)',
        accelerate:  'var(--fk-motion-easing-accelerate)',
        spring:      'var(--fk-motion-easing-spring)',
      },
      zIndex: {
        base:    'var(--fk-z-base)',
        raised:  'var(--fk-z-raised)',
        dropdown:'var(--fk-z-dropdown)',
        sticky:  'var(--fk-z-sticky)',
        modal:   'var(--fk-z-modal)',
        toast:   'var(--fk-z-toast)',
        tooltip: 'var(--fk-z-tooltip)',
      },
    },
  },
  plugins: [
    require('@tailwindcss/forms'),
  ],
} satisfies Config;
```

#### `styles.scss` raíz (estructura recomendada)

```scss
/* 1. Tailwind directives */
@tailwind base;
@tailwind components;
@tailwind utilities;

/* 2. Angular Material */
@use '@angular/material' as mat;
@include mat.core();

/* 3. Tokens del sistema (custom properties) */
@import 'styles/tokens-freshkampo';

/* 4. Fuente Inter */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* 5. Overrides de Angular Material con tokens Freshkampo */
@import 'styles/material-overrides';

/* 6. Capa de componentes Tailwind propios del sistema */
@layer components {
  /* Botón primario */
  .btn-primary {
    @apply inline-flex items-center justify-center gap-2
           h-control-md px-space-4 rounded-md
           bg-theme-primary text-theme-on-primary font-medium
           transition-colors duration-normal ease-standard
           hover:bg-theme-primary-hover active:bg-theme-primary-active
           focus-visible:outline-none focus-visible:ring-2
           focus-visible:ring-border-focus focus-visible:ring-offset-2
           disabled:opacity-50 disabled:cursor-not-allowed;
  }

  /* Botón secundario (outline) */
  .btn-secondary {
    @apply inline-flex items-center justify-center gap-2
           h-control-md px-space-4 rounded-md
           bg-transparent border border-border
           text-text-primary font-medium
           transition-colors duration-normal ease-standard
           hover:bg-theme-primary-soft active:bg-theme-primary-soft
           focus-visible:outline-none focus-visible:ring-2
           focus-visible:ring-border-focus focus-visible:ring-offset-2
           disabled:opacity-50 disabled:cursor-not-allowed;
  }

  /* Botón destructivo */
  .btn-destructive {
    @apply inline-flex items-center justify-center gap-2
           h-control-md px-space-4 rounded-md
           bg-error text-[var(--fk-global-text-inverse)] font-medium
           transition-colors duration-normal ease-standard
           hover:opacity-90 active:opacity-80
           focus-visible:outline-none focus-visible:ring-2
           focus-visible:ring-error focus-visible:ring-offset-2
           disabled:opacity-50 disabled:cursor-not-allowed;
  }

  /* Input de texto */
  .input-field {
    @apply w-full h-control-md px-space-3 rounded-sm
           bg-surface border border-border text-text-primary text-body
           placeholder:text-text-secondary
           transition-colors duration-fast ease-standard
           focus:outline-none focus:ring-2 focus:ring-border-focus
           disabled:bg-bg-subtle disabled:text-text-disabled disabled:cursor-not-allowed;
  }

  /* Label de formulario */
  .input-label {
    @apply block text-body-sm font-medium text-text-primary mb-space-1;
  }

  /* Helper / error text */
  .input-helper { @apply text-caption text-text-secondary mt-space-1; }
  .input-error   { @apply text-caption text-error mt-space-1; }

  /* Card base */
  .card {
    @apply bg-surface rounded-lg shadow-sm border border-border-subtle p-space-4;
  }

  /* Badge */
  .badge-primary {
    @apply inline-flex items-center gap-1 px-space-2 py-0.5
           text-caption font-medium rounded-full
           bg-theme-primary-soft text-theme-primary;
  }
  .badge-success { @apply badge-primary bg-success-soft text-success; }
  .badge-error   { @apply badge-primary bg-error-soft text-error; }
  .badge-warning { @apply badge-primary bg-warning-soft text-warning; }
}
```

> **Nota:** La capa `@layer components` permite extender clases Tailwind con las utilidades del sistema. Los componentes Angular usan estas clases directamente en el template, sin SCSS por componente.

#### Angular Material — overrides de tema (`src/styles/_material-overrides.scss`)

```scss
@use '@angular/material' as mat;

// Angular Material consume los tokens CSS — no necesita SCSS variables intermedias.
// Solo se sobreescriben propiedades MDC que Material no expone como clase Tailwind.

.mat-mdc-button.mat-primary {
  --mdc-filled-button-container-color:   var(--fk-theme-primary);
  --mdc-filled-button-label-text-color:  var(--fk-theme-on-primary);
  --mdc-filled-button-container-shape:   var(--fk-radius-md);
  --mdc-filled-button-container-height:  var(--fk-control-md);
}

.mat-mdc-form-field {
  --mdc-outlined-text-field-outline-color:       var(--fk-global-border-default);
  --mdc-outlined-text-field-focus-outline-color: var(--fk-theme-primary);
  --mdc-outlined-text-field-container-shape:     var(--fk-radius-sm);
  --mdc-outlined-text-field-label-text-color:    var(--fk-global-text-secondary);
  --mdc-outlined-text-field-error-outline-color: var(--fk-global-status-error);
}

.mat-mdc-card {
  --mdc-elevated-card-container-shape: var(--fk-radius-lg);
  box-shadow: var(--fk-shadow-sm);
}

.mat-mdc-dialog-container  { --mdc-dialog-container-shape:    var(--fk-radius-xl); }
.mat-mdc-snack-bar-container { --mdc-snackbar-container-shape: var(--fk-radius-md); }

.mat-mdc-chip {
  --mdc-chip-container-shape-radius: var(--fk-radius-sm);
  height: 32px;
}
```

#### Ejemplo de componente Angular con Tailwind (`visit-card.component.ts`)

```typescript
import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { NgIconComponent, provideIcons } from '@ng-icons/core';
import { heroMapPin, heroCalendarDays, heroCheckCircle } from '@ng-icons/heroicons/outline';

interface Visit {
  id: string;
  farmName: string;
  date: string;
  status: 'approved' | 'pending' | 'rejected';
}

@Component({
  selector: 'fk-visit-card',
  standalone: true,
  imports: [CommonModule, NgIconComponent],
  viewProviders: [provideIcons({ heroMapPin, heroCalendarDays, heroCheckCircle })],
  template: `
    <article class="card flex gap-space-3">
      <!-- Ícono temático -->
      <div class="flex-shrink-0 w-10 h-10 rounded-md bg-theme-primary-soft
                  flex items-center justify-center">
        <ng-icon name="heroMapPin" size="20"
                 class="text-theme-primary" aria-hidden="true" />
      </div>

      <!-- Contenido -->
      <div class="flex flex-col gap-space-1 min-w-0">
        <p class="text-body font-medium text-text-primary truncate">{{ visit.farmName }}</p>

        <div class="flex items-center gap-space-1 text-body-sm text-text-secondary">
          <ng-icon name="heroCalendarDays" size="14" aria-hidden="true" />
          <span>{{ visit.date }}</span>
        </div>
      </div>

      <!-- Badge de estado -->
      <span [ngClass]="statusClass" class="ml-auto self-start">
        {{ statusLabel }}
      </span>
    </article>
  `,
})
export class VisitCardComponent {
  @Input({ required: true }) visit!: Visit;

  get statusClass(): string {
    return {
      approved: 'badge-success',
      pending:  'badge-warning',
      rejected: 'badge-error',
    }[this.visit.status];
  }

  get statusLabel(): string {
    return { approved: 'Aprobado', pending: 'Pendiente', rejected: 'Rechazado' }[this.visit.status];
  }
}
```

#### `app.component.ts` — inicialización del tema

```typescript
import { Component, OnInit } from '@angular/core';
import { ThemeService } from './core/theme/theme.service';

@Component({
  selector: 'app-root',
  standalone: true,
  template: `<router-outlet />`,
})
export class AppComponent implements OnInit {
  constructor(private themeService: ThemeService) {}

  ngOnInit(): void {
    // El efecto del servicio ya aplica data-theme / data-mode al <html>.
    // Tailwind detecta [data-mode="dark"] automáticamente.
    this.themeService.setTheme('arandano');
  }
}
```

> **Flujo completo:** `ThemeService` escribe `data-theme` y `data-mode` en `<html>` → las CSS custom properties del `:root` cambian → Tailwind lee las variables via `var(--...)` → los componentes reflejan el nuevo tema sin re-render ni cambio de clases.

### 13.5 Next.js (App Router) — implementación completa

#### Fuente Inter con `next/font` (`src/app/layout.tsx`)

```typescript
import { Inter } from 'next/font/google';
import { ThemeScript } from '@/components/ThemeScript';
import '@/styles/tokens.css';
import '@/styles/globals.css';

const inter = Inter({
  subsets: ['latin'],
  variable: '--font-inter',
  display: 'swap',
});

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="es" suppressHydrationWarning>
      <head>
        {/* Script inline que aplica el tema ANTES del primer render — evita flash */}
        <ThemeScript />
      </head>
      <body className={inter.variable}>
        {children}
      </body>
    </html>
  );
}
```

#### ThemeScript — sin flash en SSR (`src/components/ThemeScript.tsx`)

```typescript
// Componente que inyecta un script inline en <head> para leer
// localStorage y aplicar data-theme / data-mode antes del paint.
export function ThemeScript() {
  const script = `
    (function() {
      try {
        var theme = localStorage.getItem('fk-theme') || 'arandano';
        var mode  = localStorage.getItem('fk-mode')  ||
          (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
        document.documentElement.setAttribute('data-theme', theme);
        document.documentElement.setAttribute('data-mode',  mode);
      } catch(e) {}
    })();
  `;
  return <script dangerouslySetInnerHTML={{ __html: script }} />;
}
```

#### useTheme hook para Next.js (`src/hooks/useTheme.ts`)

```typescript
'use client';

import { useCallback, useEffect, useState } from 'react';

export type ThemeName =
  'arandano' | 'fresa' | 'aguacate' | 'esparrago' |
  'frambuesa' | 'higo' | 'zarzamora';
export type ColorMode = 'light' | 'dark';

export function useTheme() {
  const [themeName, setThemeState] = useState<ThemeName>('arandano');
  const [colorMode, setModeState]  = useState<ColorMode>('light');

  // Leer valores iniciales del DOM (aplicados por ThemeScript)
  useEffect(() => {
    const root = document.documentElement;
    setThemeState(
      (root.getAttribute('data-theme') as ThemeName) ?? 'arandano'
    );
    setModeState(
      (root.getAttribute('data-mode') as ColorMode) ?? 'light'
    );
  }, []);

  const setTheme = useCallback((name: ThemeName) => {
    document.documentElement.setAttribute('data-theme', name);
    localStorage.setItem('fk-theme', name);
    setThemeState(name);
  }, []);

  const setMode = useCallback((mode: ColorMode) => {
    document.documentElement.setAttribute('data-mode', mode);
    localStorage.setItem('fk-mode', mode);
    setModeState(mode);
  }, []);

  const toggleMode = useCallback(() => {
    setMode(colorMode === 'light' ? 'dark' : 'light');
  }, [colorMode, setMode]);

  return { themeName, colorMode, isDark: colorMode === 'dark',
           setTheme, setMode, toggleMode };
}
```

#### Integración con Tailwind CSS (`tailwind.config.ts`)

Si el proyecto usa Tailwind, los tokens se exponen como custom properties y se mapean al config de Tailwind para tener clases como `bg-surface`, `text-primary`, `rounded-md`, etc.

```typescript
import type { Config } from 'tailwindcss';

const config: Config = {
  content: ['./src/**/*.{ts,tsx}'],
  // darkMode por atributo, no por clase
  darkMode: ['selector', '[data-mode="dark"]'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['var(--fk-font-family-sans)', 'system-ui', 'sans-serif'],
      },
      colors: {
        background: {
          default: 'var(--fk-global-background-default)',
        },
        surface: {
          DEFAULT: 'var(--fk-global-surface-default)',
          elevated: 'var(--fk-global-surface-elevated)',
          carton: 'var(--fk-global-surface-carton)',
        },
        text: {
          primary:   'var(--fk-global-text-primary)',
          secondary: 'var(--fk-global-text-secondary)',
          disabled:  'var(--fk-global-text-disabled)',
          inverse:   'var(--fk-global-text-inverse)',
        },
        border: {
          subtle:  'var(--fk-global-border-subtle)',
          DEFAULT: 'var(--fk-global-border-default)',
          focus:   'var(--fk-global-border-focus)',
        },
        status: {
          success: 'var(--fk-global-status-success)',
          warning: 'var(--fk-global-status-warning)',
          error:   'var(--fk-global-status-error)',
          info:    'var(--fk-global-status-info)',
        },
        theme: {
          primary:    'var(--fk-theme-primary)',
          hover:      'var(--fk-theme-primary-hover)',
          active:     'var(--fk-theme-primary-active)',
          soft:       'var(--fk-theme-primary-soft)',
          secondary:  'var(--fk-theme-secondary)',
          accent:     'var(--fk-theme-accent)',
          'on-primary':'var(--fk-theme-on-primary)',
          'on-accent': 'var(--fk-theme-on-accent)',
        },
      },
      borderRadius: {
        xs:   'var(--fk-radius-xs)',
        sm:   'var(--fk-radius-sm)',
        md:   'var(--fk-radius-md)',
        lg:   'var(--fk-radius-lg)',
        xl:   'var(--fk-radius-xl)',
        full: 'var(--fk-radius-full)',
      },
      spacing: {
        // Mapear la escala de Freshkampo sobre Tailwind
        // space.1=4px ya coincide con p-1 de Tailwind (base 4px), pero
        // los tokens nombrados quedan disponibles como clases .gap-fk-4, etc.
      },
      boxShadow: {
        xs: 'var(--fk-shadow-xs)',
        sm: 'var(--fk-shadow-sm)',
        md: 'var(--fk-shadow-md)',
        lg: 'var(--fk-shadow-lg)',
        xl: 'var(--fk-shadow-xl)',
      },
      screens: {
        sm:  '640px',
        md:  '768px',
        lg:  '1024px',
        xl:  '1280px',
        '2xl': '1440px',
      },
      transitionDuration: {
        instant: '50ms',
        fast:    '100ms',
        normal:  '200ms',
        slow:    '300ms',
      },
      transitionTimingFunction: {
        standard:    'cubic-bezier(0.4, 0, 0.2, 1)',
        decelerate:  'cubic-bezier(0, 0, 0.2, 1)',
        accelerate:  'cubic-bezier(0.4, 0, 1, 1)',
        spring:      'cubic-bezier(0.34, 1.56, 0.64, 1)',
      },
      zIndex: {
        base:     '0',
        raised:   '10',
        dropdown: '100',
        sticky:   '200',
        overlay:  '300',
        modal:    '400',
        toast:    '500',
        tooltip:  '600',
      },
    },
  },
  plugins: [],
};

export default config;
```

#### Uso en componentes Next.js

```typescript
// Con Tailwind
export function PrimaryButton({ label, onClick }: { label: string; onClick: () => void }) {
  return (
    <button
      onClick={onClick}
      className="
        h-[var(--fk-control-md)] px-5
        bg-theme-primary hover:bg-theme-hover active:bg-theme-active
        text-text-inverse font-semibold text-sm tracking-wide
        rounded-md
        transition-[background-color] duration-fast ease-standard
        focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[var(--fk-theme-primary)]
        disabled:opacity-40 disabled:cursor-not-allowed
      "
    >
      {label}
    </button>
  );
}

// Sin Tailwind (CSS Modules)
// button.module.css
// .btn { height: var(--fk-control-md); background: var(--fk-theme-primary); ... }
```

### 13.6 Configuración de proyecto

```json
{
  "designSystem": "freshkampo-v2",
  "theme": "aguacate",
  "darkMode": false
}
```

---

## 14. Casos de uso recomendados

| Tema | Aplicar cuando el producto requiera |
|---|---|
| **Arándano** | Producto core corporativo, dashboards generales, módulos transversales |
| **Fresa** | Ventas, operación comercial, acciones urgentes, CTAs de alta prioridad |
| **Aguacate** | Origen, cadena productiva, identidad agro |
| **Espárrago** | Trazabilidad de campo, sostenibilidad, certificaciones |
| **Higo** | Paneles ejecutivos, experiencias internas premium |
| **Zarzamora** | Productos analíticos, reporting avanzado, herramientas técnicas |
| **Frambuesa** | Flujos relacionales, comunicación interna, campañas de adopción |

---

## 15. Checklist de revisión UI

### Tokens y tema
- [ ] ¿El proyecto usa exactamente un solo tema activo?
- [ ] ¿Los neutrales, spacing, radios y alturas coinciden con la base global?
- [ ] ¿La implementación consume tokens y **no valores hardcodeados**?
- [ ] ¿El dark mode respeta el mismo modelo semántico de tokens?
- [ ] ¿Se usa `var(--fk-theme-on-primary)` como color de texto sobre botones primarios (no `#FFFFFF` directo)?
- [ ] ¿Se usa `border.focus` (= `theme.primary`) para el foco de todos los elementos interactivos?
- [ ] ¿Las excepciones visuales están comentadas con el formato `DS-EXCEPTION` y registradas?

### Componentes
- [ ] ¿Todos los botones, inputs y tabs usan `control.md` (44px) o `control.lg` (52px) según corresponda?
- [ ] ¿Focus, disabled, loading, error y success están definidos en cada componente interactivo?
- [ ] ¿Los estados de error combinan color + ícono + texto (no solo color de borde)?
- [ ] ¿Los modales tienen focus trap activo mientras están abiertos?
- [ ] ¿Los toasts de error son persistentes (no auto-dismiss)?
- [ ] ¿Los dropdowns y tooltips tienen el z-index correcto (`z.dropdown` / `z.tooltip`)?

### Formularios
- [ ] ¿Cada campo tiene label visible (no solo placeholder)?
- [ ] ¿El helper text y el error text están debajo del control, alineados a la izquierda?
- [ ] ¿La acción principal del formulario es la más prominente del flujo?
- [ ] ¿Los formularios con más de 5 campos usan el patrón Stepper?

### Dashboard y datos
- [ ] ¿El dashboard evita color innecesario y prioriza jerarquía visual?
- [ ] ¿Cada vista usa máximo un color temático dominante?
- [ ] ¿Los KPIs numéricos usan `font-variant-numeric: tabular-nums`?
- [ ] ¿Las tablas tienen estados de carga (skeleton), vacío y error definidos?
- [ ] ¿Las gráficas usan la paleta de series definida (no el color temático directamente)?
- [ ] ¿Los delta badges de KPIs usan el color semántico correcto según si el KPI debe subir o bajar?

### Navegación
- [ ] ¿El patrón de navegación elegido corresponde a la plataforma y número de secciones?
- [ ] ¿La profundidad de navegación no supera los 4 niveles en ninguna plataforma?
- [ ] ¿En mobile se usa Bottom Sheet en lugar de Modal centrado para acciones contextuales?

### Iconografía
- [ ] ¿Se usa Heroicons v2 como set principal (o se documenta la excepción)?
- [ ] ¿Los íconos usan el wrapper `Icon` / `FKIcon` del proyecto (no el SVG crudo directo)?
- [ ] ¿Todos los íconos están dimensionados con tokens `icon.*` (no valores ad hoc)?
- [ ] ¿Los íconos usan tokens semánticos de color (no hex hardcodeados)?
- [ ] ¿Los íconos de navegación activa usan la variante `solid` y el resto `outline`?
- [ ] ¿Los íconos de acción clave usan el mapeo semántico Freshkampo (sección 8.32.5)?
- [ ] ¿No se mezclan más de dos sets iconográficos distintos en la misma pantalla?

### Accesibilidad
- [ ] ¿Todos los elementos interactivos tienen touch target mínimo de 44×44px?
- [ ] ¿El contraste de todos los textos cumple WCAG AA mínimo (4.5:1 normal, 3:1 grande)?
- [ ] ¿El contraste de `theme.onPrimary` sobre `theme.primary` cumple 4.5:1 en ambos modos?
- [ ] ¿Se respeta `prefers-reduced-motion` en web?
- [ ] ¿Los íconos funcionales tienen etiqueta accesible (`aria-label` en el contenedor interactivo)?
- [ ] ¿Los íconos puramente decorativos tienen `aria-hidden="true"`?
- [ ] ¿Los íconos de estado (error/éxito) tienen `role="img"` y `aria-label` descriptivo?
- [ ] ¿Ningún elemento usa `text-white/70`, `text-white/40` u opacidad sobre fondo de color?
- [ ] ¿El texto sobre `bg-theme-primary` usa `text-theme-on-primary` (no `text-white` hardcodeado)?
- [ ] ¿El texto sobre `bg-theme-accent` usa `text-theme-on-accent` (no `text-gray-900` ni `text-white`)?
- [ ] ¿`text-theme-accent` solo aparece sobre fondos neutros (bg-default, surface, surface-tint)?
- [ ] **[Tema Fresa]** ¿`bg-theme-accent` (`#D74B36`, 4.24:1) se usa únicamente con texto bold ≥ 14px? Si hay texto de cuerpo pequeño sobre ese fondo, reemplazar por `bg-theme-primary-soft`. (Ver §11.1)

### Estados de pantalla
- [ ] ¿Cada vista tiene definido su estado de carga (skeleton o spinner según contexto)?
- [ ] ¿Cada vista tiene definido su estado vacío con mensaje contextual y CTA?
- [ ] ¿Los errores de red y de servidor tienen estados visuales diferenciados?
- [ ] ¿Los estados de éxito tienen el nivel de feedback correcto según la criticidad de la acción?

### Gobernanza
- [ ] ¿Los nuevos componentes propios del proyecto están documentados con el formato RFC?
- [ ] ¿El proyecto tiene configurado el tema en `projectConfig` antes del inicio de UI?
- [ ] ¿La estructura de carpetas sigue la convención de la sección 12.6?

---

## 16. Decisión final

A partir de esta versión (v2), cualquier nuevo proyecto Freshkampo debe iniciar con la base compartida de este documento y seleccionar una sub-marca por fruta antes del inicio de UI. Las decisiones de color, estados, movimiento, elevación, componentes y tipografía quedan normalizadas.

La implementación que no respete estos tokens deja de estar alineada con el sistema y requiere revisión antes de integrarse al ecosistema Freshkampo.

Cambios respecto a v1:

**Bloque 1 — Fundamentos**
- Tokens de texto ampliados: `disabled`, `inverse`, `onPrimary`
- `status.warning` agregado con variante soft para todos los estados
- `border.focus` definido como token dinámico que toma `theme.primary`
- `surface.elevated` definido en modo claro
- Tokens de overlay / backdrop en dos opacidades (light / dark)
- Escala de z-index completa con 7 niveles nombrados
- Tokens de sombra con valores CSS exactos (5 niveles)
- Tokens de movimiento: 5 duraciones + 4 curvas de easing
- Escala tipográfica ampliada: `letter-spacing`, `H4`, `Body strong`, `Overline`, escala mobile diferenciada
- Espaciado: `space.16` y `space.20` agregados

**Bloque 5 — Gobernanza**
- Versionado semántico con tabla de tipos y reglas de notificación por nivel
- Proceso RFC completo: cuándo abrir, plantilla estándar, flujo de aprobación, estados del RFC
- Formato de changelog con plantilla de entrada y reglas de historial
- Checklist de 14 ítems para validar un nuevo tema antes de incorporarlo
- Manejo de excepciones visuales: comentario estándar en código, registro en changelog, revisión a 90 días
- Estructura de carpetas recomendada para React/Next.js, Angular y React Native/Expo
- Tokens ejecutables: estructura de archivos JSON, build propio, flujo de trabajo multi-plataforma (ver §12.7 — actualizado en v2.1 para reflejar la implementación real)

**Bloque 4 — Patrones de UX**
- Patrones de navegación: Bottom Tab Bar, Stack Navigator, Drawer (RN), Side Nav + Topbar (web), árbol de decisión por plataforma
- Reglas de profundidad máxima de navegación por plataforma
- Patrones de estado de pantalla: loading (skeleton vs spinner), empty state contextual, 3 tipos de error (red/servidor/permisos), éxito por nivel de criticidad
- Onboarding / first-use: 3 variantes con reglas de uso
- Paleta de colores para gráficas (7 series + variantes soft)
- Tabla de tipo de gráfica por caso de uso
- Anatomía y specs del KPI card con delta badge semántico
- Reglas completas de tablas: densidad, columnas, ordenamiento, selección, filtros, estados
- Patrones de gráficas específicos para contexto agro de Freshkampo

**Bloque 2 — Layout y plataformas**
- Sistema de columnas completo (4 / 8 / 12 cols según breakpoint)
- Gutters por breakpoint
- 5 patrones de layout nombrados: full width, centered narrow, sidebar+content, two column, dashboard grid, card grid
- Ritmo vertical entre secciones (escala de separación semántica)
- CSS utilitario de layout (container, grid, kpi-grid, card-grid)
- React Native / Expo: ThemeProvider completo, useTheme hook tipado, tokens dark/light, useLayout responsive, ejemplo de componente
- Angular: ThemeService con Signals, ThemeDirective, Tailwind CSS integrado con tokens Freshkampo (`tailwind.config.ts`), Angular Material overrides con CSS vars, capa `@layer components` con clases `btn-primary`, `card`, `badge-*`, `input-field`, ejemplo de componente standalone con Tailwind
- Next.js: ThemeScript sin-flash SSR, useTheme hook client, integración Tailwind CSS con todos los tokens mapeados
- Catálogo de componentes ampliado (35 componentes + sección iconografía vs 15 en v1)
- Checklist de revisión extendido (34 ítems vs 8 en v1)
- Sección 8.32 Iconografía: set oficial Heroicons v2, escala de 6 tamaños (12–48px), mapeo semántico de 24 íconos Freshkampo, reglas de accesibilidad (aria-hidden/aria-label), implementación completa en React, Angular y React Native

---

Cambios respecto a v2.0 (v2.1) — auditoría contra la implementación real de referencia (`fe-GrowersApp-react`):

- **Flutter retirado del alcance.** Eliminada la sección "Flutter ThemeData" (antes §13.5) y las ~19 referencias sueltas a Flutter en todo el documento (tabla de alcance, ruta de lectura por rol, tipografía, sombras, iconografía, breakpoints, nomenclatura, changelog). El alcance queda en Angular, React (web) y React Native (Expo) — las únicas plataformas realmente en uso. `§13.6 Next.js` y `§13.7 Configuración de proyecto` se renumeraron a `§13.5` y `§13.6` para no dejar un hueco en la numeración.
- **§12.7 reescrita:** de una config hipotética de Style Dictionary (con salida Dart) a la documentación del build real (`build-tokens.mjs`, sin dependencias externas) y sus salidas reales (CSS, SCSS, JS/TS, JSON) — coincide con `packages/tokens/README.md`.
- **§11.2 nueva — Accesibilidad de campo:** escala de texto elegida dentro de la app (persistida, techo combinado con el ajuste del SO) y modo alto contraste (overrides solo de neutrales, nunca de marca/semáforo), documentados como contrato multiplataforma a partir de la implementación de referencia RN.
- **§8.30.6 nueva — Conectividad persistente y datos offline-first:** toast de conectividad no-autodescartable, sello "actualizado hace X", y caché con revalidación por TTL + bypass manual para pull-to-refresh.
- **§8.31.1b nueva — Escalas de dominio agro:** `qualityColors` (5 grados de calidad de fruta) y escala de severidad de inocuidad, promovidas a tokens de dominio oficiales junto a la paleta categórica de gráficas.
- **§8.5d nueva — PhoneInput:** spec del campo de teléfono con selector de código de país, a partir de `PhoneInput.tsx` / `CountryCodePicker.tsx`. Catálogo de componentes: 35 → 36.
- Corrección de una referencia cruzada desactualizada: la integración de datos del AppSwitcher apuntaba a `USER_MENU_SPEC.md §5.3`, que en realidad es el tipo `ActionItem` — el tipo `AppItem` siempre vivió en §4 de ese documento.
