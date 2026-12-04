# Freshkampo DS — Tema: Frambuesa

> Este archivo es un módulo del Sistema de Diseño Freshkampo.
> Debe usarse **siempre junto con** `@Freshkampo_Sistema_Diseno_v2.md`.

---

## Identidad del tema

**Personalidad:** Cercana, cálida y humana.
**Uso recomendado:** Flujos relacionales, campañas y adopción.
**Color primario:** Rosa oscuro `#BD4264`

---

## Tokens de color del tema

| Token | Valor light | Contraste light | Valor dark | Contraste dark |
|---|---|---|---|---|
| `theme.primary` | `#BD4264` | 5.09:1 vs blanco ✅ | `#F2A7BC` | 8.50:1 vs surface ✅ |
| `theme.primary.hover` | `#AA3B5A` | 6.03:1 vs blanco ✅ | `#F5B8C8` | — |
| `theme.primary.active` | `#A33956` | 6.41:1 vs blanco ✅ | `#BD4264` | — |
| `theme.primary.soft` | `#FBEFF3` | — | `#243041` | — |
| `theme.secondary` | `#DF708F` | — | `#DF708F` | — |
| `theme.accent` | `#E2899D` | — | `#E2899D` | — |
| `theme.onPrimary` | `#FFFFFF` | 5.09:1 vs primary ✅ | `#111827` | 9.32:1 vs primary ✅ |
| `theme.onAccent` | `#111827` | 7.01:1 vs accent ✅ | `#111827` | — |
| `theme.surfaceTint` | `#FFF7F9` | — | `#1F2937` | — |
| `theme.borderTint` | `#F2D6DE` | — | `#334155` | — |

> **v2 — cambios vs v1:** `primary` ajustado de `#CB476B` a `#BD4264` (fallaba en bg.default 4.32:1 y en soft 4.03:1). `onPrimary` dark cambiado a `#111827`.

---

## Aplicación del tema en CSS

```css
[data-theme="frambuesa"] {
  --theme-primary:       #BD4264;
  --theme-primary-hover: #AA3B5A;
  --theme-primary-active:#A33956;
  --theme-primary-soft:  #FBEFF3;
  --theme-secondary:     #DF708F;
  --theme-accent:        #E2899D;
  --theme-on-primary:    #FFFFFF;
  --theme-on-accent:     #111827;
  --theme-surface-tint:  #FFF7F9;
  --theme-border-tint:   #F2D6DE;
}

[data-theme="frambuesa"][data-mode="dark"] {
  --theme-primary:       #F2A7BC;
  --theme-primary-hover: #F5B8C8;
  --theme-primary-active:#BD4264;
  --theme-primary-soft:  #243041;
  --theme-on-primary:    #111827;
  --theme-surface-tint:  #1F2937;
  --theme-border-tint:   #334155;
}
```
