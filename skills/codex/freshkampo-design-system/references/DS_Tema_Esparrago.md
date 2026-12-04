# Freshkampo DS — Tema: Espárrago

> Este archivo es un módulo del Sistema de Diseño Freshkampo.
> Debe usarse **siempre junto con** `@Freshkampo_Sistema_Diseno_v2.md`.

---

## Identidad del tema

**Personalidad:** Natural, sostenible y de campo.
**Uso recomendado:** Trazabilidad, sostenibilidad y campo.
**Color primario:** Verde campo `#607B32`

---

## Tokens de color del tema

| Token | Valor light | Contraste light | Valor dark | Contraste dark |
|---|---|---|---|---|
| `theme.primary` | `#607B32` | 4.80:1 vs blanco ✅ | `#BFD98A` | 10.41:1 vs surface ✅ AAA |
| `theme.primary.hover` | `#566F2D` | 5.66:1 vs blanco ✅ | `#CCE39A` | — |
| `theme.primary.active` | `#4F6529` | 6.51:1 vs blanco ✅ | `#607B32` | — |
| `theme.primary.soft` | `#F6F9EE` | — | `#243041` | — |
| `theme.secondary` | `#9AC356` | — | `#9AC356` | — |
| `theme.accent` | `#D7DD50` | — | `#D7DD50` | — |
| `theme.onPrimary` | `#FFFFFF` | 4.80:1 vs primary ✅ | `#111827` | 11.41:1 vs primary ✅ AAA |
| `theme.onAccent` | `#111827` | 12.12:1 vs accent ✅ AAA | `#111827` | — |
| `theme.surfaceTint` | `#FCFDF8` | — | `#1F2937` | — |
| `theme.borderTint` | `#E4EACF` | — | `#334155` | — |

> **v2 — cambios vs v1:** `primary` corregido de `#789A3F` a `#607B32` — el verde original fallaba en todos los checks light (3.23:1). El verde oscurecido mantiene la personalidad natural del tema. `hover` y `active` ajustados proporcionalmente.

---

## Aplicación del tema en CSS

```css
[data-theme="esparrago"] {
  --theme-primary:       #607B32;
  --theme-primary-hover: #566F2D;
  --theme-primary-active:#4F6529;
  --theme-primary-soft:  #F6F9EE;
  --theme-secondary:     #9AC356;
  --theme-accent:        #D7DD50;
  --theme-on-primary:    #FFFFFF;
  --theme-on-accent:     #111827;
  --theme-surface-tint:  #FCFDF8;
  --theme-border-tint:   #E4EACF;
}

[data-theme="esparrago"][data-mode="dark"] {
  --theme-primary:       #BFD98A;
  --theme-primary-hover: #CCE39A;
  --theme-primary-active:#607B32;
  --theme-primary-soft:  #243041;
  --theme-on-primary:    #111827;
  --theme-surface-tint:  #1F2937;
  --theme-border-tint:   #334155;
}
```
