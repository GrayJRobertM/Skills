# Freshkampo DS — Tema: Higo

> Este archivo es un módulo del Sistema de Diseño Freshkampo.
> Debe usarse **siempre junto con** `@Freshkampo_Sistema_Diseno_v2.md`.

---

## Identidad del tema

**Personalidad:** Sofisticada, distintiva y con carácter.
**Uso recomendado:** Paneles ejecutivos y productos diferenciados.
**Color primario:** Morado oscuro `#68407B`

---

## Tokens de color del tema

| Token | Valor light | Contraste light | Valor dark | Contraste dark |
|---|---|---|---|---|
| `theme.primary` | `#68407B` | 8.05:1 vs blanco ✅ AAA | `#C59ED6` | 7.12:1 vs surface ✅ AAA |
| `theme.primary.hover` | `#5D396E` | 9.52:1 vs blanco ✅ AAA | `#D0AFE0` | — |
| `theme.primary.active` | `#532E64` | 11.14:1 vs blanco ✅ AAA | `#68407B` | — |
| `theme.primary.soft` | `#F4EEF7` | — | `#243041` | — |
| `theme.secondary` | `#8F5CA4` | — | `#8F5CA4` | — |
| `theme.accent` | `#D4BC9D` | — | `#D4BC9D` | — |
| `theme.onPrimary` | `#FFFFFF` | 8.05:1 vs primary ✅ AAA | `#111827` | 7.80:1 vs primary ✅ AAA |
| `theme.onAccent` | `#111827` | 9.70:1 vs accent ✅ | `#111827` | — |
| `theme.surfaceTint` | `#FBF8FC` | — | `#1F2937` | — |
| `theme.borderTint` | `#E8DDEE` | — | `#334155` | — |

> **v2 — cambios vs v1:** Light mode no requirió cambios (ya cumplía AAA en todos los tokens). Solo se corrigió `onPrimary` dark de `#FFFFFF` a `#111827`.

---

## Aplicación del tema en CSS

```css
[data-theme="higo"] {
  --theme-primary:       #68407B;
  --theme-primary-hover: #5D396E;
  --theme-primary-active:#532E64;
  --theme-primary-soft:  #F4EEF7;
  --theme-secondary:     #8F5CA4;
  --theme-accent:        #D4BC9D;
  --theme-on-primary:    #FFFFFF;
  --theme-on-accent:     #111827;
  --theme-surface-tint:  #FBF8FC;
  --theme-border-tint:   #E8DDEE;
}

[data-theme="higo"][data-mode="dark"] {
  --theme-primary:       #C59ED6;
  --theme-primary-hover: #D0AFE0;
  --theme-primary-active:#68407B;
  --theme-primary-soft:  #243041;
  --theme-on-primary:    #111827;
  --theme-surface-tint:  #1F2937;
  --theme-border-tint:   #334155;
}
```
