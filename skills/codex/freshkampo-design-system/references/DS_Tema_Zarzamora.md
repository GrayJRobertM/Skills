# Freshkampo DS — Tema: Zarzamora

> Este archivo es un módulo del Sistema de Diseño Freshkampo.
> Debe usarse **siempre junto con** `@Freshkampo_Sistema_Diseno_v2.md`.

---

## Identidad del tema

**Personalidad:** Elegante, tecnológica y premium.
**Uso recomendado:** Productos analíticos, premium o ejecutivos.
**Color primario:** Púrpura medio `#7862A6`

---

## Tokens de color del tema

| Token | Valor light | Contraste light | Valor dark | Contraste dark |
|---|---|---|---|---|
| `theme.primary` | `#7862A6` | 5.13:1 vs blanco ✅ | `#B8A7D9` | 7.37:1 vs surface ✅ |
| `theme.primary.hover` | `#6B5794` | 6.15:1 vs blanco ✅ | `#C4B6E3` | — |
| `theme.primary.active` | `#5F4D83` | 7.30:1 vs blanco ✅ | `#7862A6` | — |
| `theme.primary.soft` | `#F3F0F8` | — | `#243041` | — |
| `theme.secondary` | `#9889BC` | — | `#9889BC` | — |
| `theme.accent` | `#D4BC9D` | — | `#D4BC9D` | — |
| `theme.onPrimary` | `#FFFFFF` | 5.13:1 vs primary ✅ | `#111827` | 8.08:1 vs primary ✅ |
| `theme.onAccent` | `#111827` | 9.70:1 vs accent ✅ | `#111827` | — |
| `theme.surfaceTint` | `#F8F5FC` | — | `#1F2937` | — |
| `theme.borderTint` | `#E8DDEE` | — | `#334155` | — |

> **v2 — cambios vs v1:** `primary` ajustado de `#7C65AB` a `#7862A6` (+contraste soft bg). `onPrimary` dark cambiado de `#FFFFFF` a `#111827` (blanco fallaba 2.19:1 sobre el pastel). **v2.1:** `onAccent` agregado.

---

## Aplicación del tema en CSS

```css
[data-theme="zarzamora"] {
  --theme-primary:       #7862A6;
  --theme-primary-hover: #6B5794;
  --theme-primary-active:#5F4D83;
  --theme-primary-soft:  #F3F0F8;
  --theme-secondary:     #9889BC;
  --theme-accent:        #D4BC9D;
  --theme-on-primary:    #FFFFFF;
  --theme-on-accent:     #111827;
  --theme-surface-tint:  #F8F5FC;
  --theme-border-tint:   #E8DDEE;
}

[data-theme="zarzamora"][data-mode="dark"] {
  --theme-primary:       #B8A7D9;
  --theme-primary-hover: #C4B6E3;
  --theme-primary-active:#7862A6;
  --theme-primary-soft:  #243041;
  --theme-on-primary:    #111827;
  --theme-surface-tint:  #1F2937;
  --theme-border-tint:   #334155;
}
```
