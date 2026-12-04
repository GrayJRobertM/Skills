# Runbook — Arquitectura y Adopción del DS

Pasos para conectar cualquier proyecto FreshKampo al DS centralizado (`@freshkampo/tokens`
+ linters). Probado en `fe-appvisitas-inocuidad-react`. Sigue la sección de tu stack.

> **Regla de oro:** instalar y conectar primero (no rompe nada), migrar después.
> El linter arranca en `warn` para revelar la deuda sin bloquear el build.

> Este documento absorbe `PLAN_IMPLEMENTACION_DS.md` (retirado como archivo independiente
> — ver §9 para lo que aún no se ha hecho). El plan original describía cómo *construir*
> `packages/tokens` y `packages/eslint-config`; ese trabajo ya está hecho, así que este
> runbook ahora describe cómo *usar* lo que ya existe.

---

## 0. Filosofía: por qué dejas de auditar

Antes tenías la **ley escrita** (la spec `Freshkampo_Sistema_Diseno_v2.md`) pero no los
**candados** que la hacen cumplir sola. El principio que elimina las auditorías repetidas:

> **Cada regla del Checklist §15 que pueda volverse una verificación automática, deja de ser una auditoría manual.**

El humano solo revisa lo que la máquina no puede juzgar (jerarquía visual, tono, UX). Todo lo
mecánico (¿hay un hex hardcodeado? ¿el touch target es < 44px? ¿se usó `text-white` sobre
primary?) lo bloquea el linter **antes del commit**, en cada proyecto.

Las 3 capas de confiabilidad:

| Capa | Qué garantiza | Mecanismo | Estado |
|---|---|---|---|
| **1. Tokens centralizados** | "Mismo cara" web/mobile — el `#296199` sale de UN archivo | `@freshkampo/tokens` (build propio, `build-tokens.mjs`) | ✅ Completa — ver §1 |
| **2. Linter local** | Imposible hardcodear valores fuera del sistema | `@freshkampo/eslint-config` + `@freshkampo/stylelint-config` | ✅ Completa — ver §1 |
| **3. Pre-commit hook** | El código que no cumple no llega ni al repo | `husky` + `lint-staged` por proyecto | ⚙️ Por proyecto — ver §6 |

---

## 1. Estado de la implementación

| Fase | Entregable | Estado | Documentación |
|---|---|---|---|
| Fase 1 — Tokens ejecutables | `packages/tokens` compila CSS + SCSS + TS + JSON desde una sola fuente JSON | ✅ Completa | [`packages/tokens/README.md`](packages/tokens/README.md) |
| Fase 2 — Candados de linter | `packages/eslint-config` y `packages/stylelint-config` publicados | ✅ Completa | [`packages/eslint-config/README.md`](packages/eslint-config/README.md) |
| Fase 3 — Adopción por proyecto | Conectar cada proyecto frontend al DS | ⚙️ En curso, incremental | Este documento (§2 en adelante) |

> **Nota de implementación real:** el build de tokens usa un script propio (`build-tokens.mjs`), no
> Style Dictionary como se planteó originalmente — es más simple y no requiere una dependencia
> adicional. Genera exactamente lo que los proyectos consumen hoy: `build/css/tokens.css`,
> `build/css/themes.css`, `build/scss/_tokens.scss`, `build/ts/tokens.js` (+`.d.ts`) y
> `build/json/tokens.json`. No hay salida Dart/Flutter — esa plataforma no forma parte del alcance
> del DS.

---

## 2. Paso 0 — Común a todos los stacks

1. **Elegir el tema** del proyecto (una sola fruta, §3.3): arandano (default), fresa,
   aguacate, esparrago, higo, frambuesa, zarzamora.

2. **Instalar el paquete de tokens** (dependencia `file:` mientras no haya registro npm privado):
   ```bash
   # ruta relativa desde el proyecto hasta el monorepo
   npm install "file:../../fk-design-system/packages/tokens" --legacy-peer-deps
   ```
   > `--legacy-peer-deps` solo si el proyecto usa React 19 / Expo (conflictos de peer).

3. **Verificar resolución:**
   ```bash
   node --input-type=module -e "import('@freshkampo/tokens/ts').then(t=>console.log(t.resolveTokens('fresa')['theme-primary']))"
   ```

---

## 3. A) React Native / Expo  (fe-PortalVisitas-react, fe-AppStorage-react)

1. Pasos §2.

2. **Punto único de tokens.** Crear (o adaptar) `src/theme/` que derive del paquete —
   NO copiar hex. Patrón usado en inocuidad (`mobile-shell-foundation.tsx`):
   ```ts
   import { baseLight, themes, type ThemeName } from '@freshkampo/tokens/ts';
   const px = (v?: string) => parseInt(String(v ?? '0'), 10); // RN usa números

   export const FkTokens = {
     backgroundDefault: baseLight['color-background-default'],
     space4: px(baseLight['space-4']),
     // ...resto de tokens
   };
   export function themeColors(name: ThemeName) {
     const t = themes[name].light;
     return { primary: t['primary'], onPrimary: t['on-primary'] /* ... */ };
   }
   ```
   > Si el proyecto YA tiene un objeto de tokens propio, **mantén su API** y solo cambia
   > la fuente de los valores (como hicimos). Así no tocas las pantallas que lo consumen.

3. **Dark mode** (opcional, ya disponible): usar `resolveTokens(tema, 'dark')` o `baseDark`.

4. **ESLint** (warn):
   ```bash
   npm install --save-dev --legacy-peer-deps eslint typescript-eslint \
     eslint-plugin-react-hooks "file:../../fk-design-system/packages/eslint-config"
   ```
   `eslint.config.js`:
   ```js
   import tseslint from 'typescript-eslint';
   import freshkampo from '@freshkampo/eslint-config';
   import reactHooks from 'eslint-plugin-react-hooks';
   export default [
     { files: ['src/**/*.{ts,tsx}'],
       languageOptions: { parser: tseslint.parser, parserOptions: { ecmaFeatures: { jsx: true } } },
       plugins: { 'react-hooks': reactHooks },
       rules: { 'react-hooks/exhaustive-deps': 'off', 'react-hooks/rules-of-hooks': 'off' } },
     ...freshkampo.warn.map(c => ({ ...c, files: ['src/**/*.{ts,tsx}'] })),
   ];
   ```

5. `npm run lint` → ver deuda. Migrar pantalla por pantalla.

---

## 4. B) Angular  (fe-PortalSafeApprove-v2-angular)

1. Pasos §2.

2. **Importar tokens SCSS + CSS** en `src/styles/styles.scss`:
   ```scss
   @use '@freshkampo/tokens/scss' as fk;          // variables $fk-*
   @import '@freshkampo/tokens/css';               // custom properties --fk-*
   @import '@freshkampo/tokens/css/themes';         // [data-theme="..."]
   ```

3. **Activar el tema** en `index.html` (o vía ThemeService, §13.4):
   ```html
   <html data-theme="arandano" data-mode="light">
   ```

4. **Usar tokens en componentes:**
   ```scss
   .btn { background: var(--theme-primary); color: var(--theme-on-primary);
          padding: var(--fk-space-4); border-radius: var(--fk-radius-md); }
   ```

5. **Stylelint** (warn):
   ```bash
   npm install --save-dev stylelint "file:../../fk-design-system/packages/stylelint-config"
   ```
   `.stylelintrc.json`:
   ```json
   { "extends": "@freshkampo/stylelint-config" }
   ```
   Para arrancar sin bloquear, correr con `--allow-empty-input` y tratar como warning en CI.

6. **ESLint** (Angular ya trae el suyo) — extender en `eslint.config.js`:
   ```js
   import freshkampo from '@freshkampo/eslint-config';
   export default [ /* config angular actual */, ...freshkampo.warn ];
   ```

---

## 5. C) Next.js  (fe-PortalVisitas-angular  — es el portal Next)

1. Pasos §2.

2. **Importar tokens** en `app/layout.tsx` (o `_app`):
   ```ts
   import '@freshkampo/tokens/css';
   import '@freshkampo/tokens/css/themes';
   ```

3. **Activar tema** en el `<html>` del layout:
   ```tsx
   <html lang="es" data-theme="arandano" data-mode="light">
   ```

4. **Tailwind (si aplica):** mapear los tokens en `tailwind.config`:
   ```js
   theme: { extend: { colors: {
     'theme-primary': 'var(--theme-primary)',
     'theme-on-primary': 'var(--theme-on-primary)',
   } } }
   ```
   Esto habilita `bg-theme-primary` / `text-theme-on-primary` (que la regla
   `on-primary-contrast` del ESLint vigila).

5. **ESLint + Stylelint** igual que Angular (secciones §4.5/§4.6).

---

## 6. Paso final — Pre-commit (todos, requiere git)

```bash
npm install --save-dev husky lint-staged
npx husky init
echo "npx lint-staged" > .husky/pre-commit
```
`package.json`:
```json
"lint-staged": {
  "*.{ts,tsx}": "eslint --fix",
  "*.{css,scss}": "stylelint --fix"
}
```
Solo lintea archivos tocados → no bloquea por deuda vieja.

---

## 7. Migración incremental (warn → error)

> **Única copia de esta guía en el repo.** `packages/eslint-config/README.md` y las referencias
> antiguas de `PLAN_IMPLEMENTACION_DS.md` apuntan aquí en vez de repetir los pasos.

1. Todo en `freshkampo.warn` → ves la deuda, no bloqueas.
2. Features nuevas nacen limpias (usan tokens desde el día 1).
3. Migras pantallas viejas reemplazando hex por tokens.
4. Cuando una carpeta esté limpia → mueves sus globs a `freshkampo.strict`.
5. Cuando todo el proyecto esté limpio → linter en CI bloqueante (siguiente nivel, ver §9).

---

## 8. Proyectos nuevos — que nazcan cumpliendo

Clonar un proyecto ya migrado como plantilla, o crear un repo `starter-fk-<stack>` por stack que
ya venga con:
- `@freshkampo/tokens` instalado y el tema de la fruta configurado.
- Linter del DS extendido (`eslint.config.js` / `.stylelintrc.json`).
- Pre-commit hook activo.
- Estructura de carpetas de §12.6.

Así un proyecto nuevo es imposible que arranque desalineado.

---

## 9. Roadmap futuro (pendiente, no bloqueante)

Lo que sigue una vez que un proyecto ya está conectado y migrado:

- **Registro npm privado** (GitHub Packages) → reemplazar las dependencias `file:` por versiones
  semánticas (`^1.0.0`), eliminando las rutas relativas entre repos.
- **CI bloqueante** — GitHub Action que corre `eslint`/`stylelint` en cada PR y bloquea el merge
  (upgrade natural una vez que un proyecto ya está en `strict` localmente).
- **Visual regression** (Chromatic / Playwright) → captura cambios visuales no intencionados.
- **Storybook** del paquete de componentes → documentación viva de los componentes de §8.
- **Repo plantilla / `create-fk-app`** por stack (ver §8) — hoy la adopción en proyecto nuevo es
  manual, siguiendo este runbook.

---

## 10. Checklist por proyecto

- [ ] Tema elegido (una sola fruta)
- [ ] `@freshkampo/tokens` instalado y resolviendo
- [ ] Fuente de tokens local derivada del paquete (cero hex copiados)
- [ ] Tema activo en el `<html>` / theme provider
- [ ] ESLint del DS en `warn`
- [ ] Stylelint del DS en `warn` (web)
- [ ] `npm run lint` corre y muestra la deuda
- [ ] Pre-commit configurado (si hay git)
- [ ] DS_INTEGRACION.md del proyecto escrito

---

## 11. Decisiones de arquitectura

- Gestor de paquetes: **npm workspaces**
- Estructura: **monorepo dedicado** (`fk-design-system/`, este repo)
- Build de tokens: **script propio** (`build-tokens.mjs`) — no Style Dictionary
- Enforcement: **linter local** (pre-commit), con ruta de upgrade a CI bloqueante (§9)
- Marca: definida en `Freshkampo_Sistema_Diseno_v2.md` — este runbook solo la conecta, no la diseña
