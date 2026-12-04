# Freshkampo DS — Tema: Aguacate

> Este archivo es un módulo del Sistema de Diseño Freshkampo.
> Debe usarse **siempre junto con** `@Freshkampo_Sistema_Diseno_v2.md`.

---

## Identidad del tema

**Personalidad:** Orgánica, agro y con mucha identidad.
**Uso recomendado:** Cadena productiva, origen y operaciones agro.
**Color primario:** Verde oliva oscuro `#51583C`

---

## Tokens de color del tema

| Token | Valor light | Contraste light | Valor dark | Contraste dark |
|---|---|---|---|---|
| `theme.primary` | `#51583C` | 7.47:1 vs blanco ✅ AAA | `#B8C78B` | 8.93:1 vs surface ✅ AAA |
| `theme.primary.hover` | `#495037` | 8.73:1 vs blanco ✅ AAA | `#C5D29B` | — |
| `theme.primary.active` | `#3F4630` | 10.85:1 vs blanco ✅ AAA | `#51583C` | — |
| `theme.primary.soft` | `#F7F8F1` | — | `#243041` | — |
| `theme.secondary` | `#9BB548` | — | `#9BB548` | — |
| `theme.accent` | `#F5E981` | — | `#F5E981` | — |
| `theme.onPrimary` | `#FFFFFF` | 7.47:1 vs primary ✅ AAA | `#111827` | 9.78:1 vs primary ✅ AAA |
| `theme.onAccent` | `#111827` | 14.24:1 vs accent ✅ AAA | `#111827` | — |
| `theme.surfaceTint` | `#FBFBF7` | — | `#1F2937` | — |
| `theme.borderTint` | `#E5E7D8` | — | `#334155` | — |

> **v2 — sin cambios de color:** Aguacate ya cumplía WCAG AAA en todos los checks (el verde oliva oscuro es naturalmente accesible). Solo se documenta el ratio de contraste verificado.

---

## Aplicación del tema en CSS

```css
[data-theme="aguacate"] {
  --theme-primary:       #51583C;
  --theme-primary-hover: #495037;
  --theme-primary-active:#3F4630;
  --theme-primary-soft:  #F7F8F1;
  --theme-secondary:     #9BB548;
  --theme-accent:        #F5E981;
  --theme-on-primary:    #FFFFFF;
  --theme-on-accent:     #111827;
  --theme-surface-tint:  #FBFBF7;
  --theme-border-tint:   #E5E7D8;
}

[data-theme="aguacate"][data-mode="dark"] {
  --theme-primary:       #B8C78B;
  --theme-primary-hover: #C5D29B;
  --theme-primary-active:#51583C;
  --theme-primary-soft:  #243041;
  --theme-on-primary:    #111827;
  --theme-surface-tint:  #1F2937;
  --theme-border-tint:   #334155;
}
```
