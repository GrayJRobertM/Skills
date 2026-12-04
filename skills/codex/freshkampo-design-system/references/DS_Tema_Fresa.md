# Freshkampo DS — Tema: Fresa

> Este archivo es un módulo del Sistema de Diseño Freshkampo.
> Debe usarse **siempre junto con** `@Freshkampo_Sistema_Diseno_v2.md`.

---

## Identidad del tema

**Personalidad:** Energética, comercial y directa.
**Uso recomendado:** Operación, ventas y CTA de alta prioridad.
**Color primario:** Rojo vivo `#C83F30`

---

## Tokens de color del tema

| Token | Valor light | Contraste light | Valor dark | Contraste dark |
|---|---|---|---|---|
| `theme.primary` | `#C83F30` | 4.99:1 vs blanco ✅ | `#F2A192` | 7.93:1 vs surface ✅ |
| `theme.primary.hover` | `#B4392B` | 5.90:1 vs blanco ✅ | `#F5B0A3` | — |
| `theme.primary.active` | `#A83528` | 6.55:1 vs blanco ✅ | `#C83F30` | — |
| `theme.primary.soft` | `#FCF1EF` | — | `#243041` | — |
| `theme.secondary` | `#E87C63` | — | `#E87C63` | — |
| `theme.accent` | `#D74B36` | — | `#D74B36` | — |
| `theme.onPrimary` | `#FFFFFF` | 4.99:1 vs primary ✅ | `#111827` | 8.69:1 vs primary ✅ |
| `theme.onAccent` | `#FFFFFF` | 4.24:1 vs accent ⚠️ | `#FFFFFF` | solo bold ≥14px |
| `theme.surfaceTint` | `#FFF7F6` | — | `#1F2937` | — |
| `theme.borderTint` | `#F3D7D1` | — | `#334155` | — |

> **Nota `onAccent`:** El blanco sobre `#D74B36` tiene contraste 4.24:1 — cumple AA solo para texto bold ≥14px. Para texto normal usar `#111827`.

> **v2 — cambios vs v1:** `primary` ajustado de `#CA4030` a `#C83F30` (fallaba soft 4.42:1). `onPrimary` dark cambiado a `#111827`. Cambio mínimo — el rojo es visualmente idéntico.

---

## Aplicación del tema en CSS

```css
[data-theme="fresa"] {
  --theme-primary:       #C83F30;
  --theme-primary-hover: #B4392B;
  --theme-primary-active:#A83528;
  --theme-primary-soft:  #FCF1EF;
  --theme-secondary:     #E87C63;
  --theme-accent:        #D74B36;
  --theme-on-primary:    #FFFFFF;
  --theme-on-accent:     #FFFFFF; /* solo bold ≥14px */
  --theme-surface-tint:  #FFF7F6;
  --theme-border-tint:   #F3D7D1;
}

[data-theme="fresa"][data-mode="dark"] {
  --theme-primary:       #F2A192;
  --theme-primary-hover: #F5B0A3;
  --theme-primary-active:#C83F30;
  --theme-primary-soft:  #243041;
  --theme-on-primary:    #111827;
  --theme-surface-tint:  #1F2937;
  --theme-border-tint:   #334155;
}
```
