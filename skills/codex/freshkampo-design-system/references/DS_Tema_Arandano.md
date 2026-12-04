# Freshkampo DS — Tema: Arándano

> Este archivo es un módulo del Sistema de Diseño Freshkampo.
> Debe usarse **siempre junto con** `@Freshkampo_Sistema_Diseno_v2.md`.

---

## Identidad del tema

**Personalidad:** Balanceada, confiable y muy digital.
**Uso recomendado:** Producto core, dashboards y módulos transversales.
**Color primario:** Azul medio `#296199`

---

## Tokens de color del tema

| Token | Valor light | Contraste light | Valor dark | Contraste dark |
|---|---|---|---|---|
| `theme.primary` | `#296199` | 6.43:1 vs blanco ✅ | `#77A6D1` | 6.29:1 vs surface ✅ |
| `theme.primary.hover` | `#245887` | 7.54:1 vs blanco ✅ | `#8FB8D9` | — |
| `theme.primary.active` | `#1F4D7A` | 9.00:1 vs blanco ✅ | `#296199` | — |
| `theme.primary.soft` | `#EEF4F8` | — | `#243041` | — |
| `theme.secondary` | `#3677A8` | — | `#3677A8` | — |
| `theme.accent` | `#6741C6` | — | `#6741C6` | — |
| `theme.onPrimary` | `#FFFFFF` | 6.43:1 vs primary ✅ | `#111827` | 6.89:1 vs primary ✅ |
| `theme.onAccent` | `#FFFFFF` | 6.67:1 vs accent ✅ | `#FFFFFF` | — |
| `theme.surfaceTint` | `#F4F8FB` | — | `#1F2937` | — |
| `theme.borderTint` | `#DCE6EE` | — | `#334155` | — |

> **v2 — cambios vs v1:** `onPrimary` dark cambiado de `#FFFFFF` a `#111827` (blanco fallaba 2.57:1 sobre el azul claro del dark mode). Light mode no requirió cambios. **v2.1:** `onAccent` agregado (blanco sobre morado oscuro).

---

## Aplicación del tema en CSS

```css
[data-theme="arandano"] {
  --theme-primary:       #296199;
  --theme-primary-hover: #245887;
  --theme-primary-active:#1F4D7A;
  --theme-primary-soft:  #EEF4F8;
  --theme-secondary:     #3677A8;
  --theme-accent:        #6741C6;
  --theme-on-primary:    #FFFFFF;
  --theme-on-accent:     #FFFFFF;
  --theme-surface-tint:  #F4F8FB;
  --theme-border-tint:   #DCE6EE;
}

[data-theme="arandano"][data-mode="dark"] {
  --theme-primary:       #77A6D1;
  --theme-primary-hover: #8FB8D9;
  --theme-primary-active:#296199;
  --theme-primary-soft:  #243041;
  --theme-on-primary:    #111827;
  --theme-surface-tint:  #1F2937;
  --theme-border-tint:   #334155;
}
```
