# Freshkampo — Prompts para Asistentes de IA

Prompts listos para usar en **Cursor**, **Claude Code**, **Copilot** o cualquier asistente con acceso a archivos.

> **Regla universal:** si el asistente genera un valor hex, un número de espaciado o un radio directamente en el código — corrígelo. Siempre deben ser tokens.

---

## 0. Cómo usar esta guía

En términos generales: **(1)** abre el prompt del stack de tu proyecto, **(2)** adjunta los archivos indicados en su sección `CONTEXTO` usando `@archivo` (Cursor) o pegándolos directamente, **(3)** reemplaza `[TAREA]` con lo que quieres implementar, **(4)** pega el prompt completo al asistente. Para implementar el DS completo en un proyecto **nuevo** desde cero, sigue los 3 pasos detallados abajo.

### 0.1 Adjuntar los archivos del DS al chat

Dependiendo del stack del proyecto, adjunta los archivos que correspondan:

**Angular o Next.js:**
```
@Freshkampo_Sistema_Diseno_v2.md
@components/login/LOGIN_SPEC.md
@components/login/login-foundation.scss
@components/reset-password/RESET_PASSWORD_SPEC.md
@components/reset-password/reset-password-foundation.scss
@components/app-shell/APP_SHELL_SPEC.md
@components/app-shell/shell-foundation.scss
@components/user-menu/USER_MENU_SPEC.md
@components/user-menu/user-menu-foundation.scss
```

**Next.js — además necesita:**
```
@components/user-menu/user-menu-foundation.tsx
```

**React Native / Expo:**
```
@Freshkampo_Sistema_Diseno_v2.md
@components/login/LOGIN_SPEC.md
@components/reset-password/RESET_PASSWORD_SPEC.md
@components/app-shell/MOBILE_SHELL_SPEC.md
@components/app-shell/mobile-shell-foundation.tsx
@components/user-menu/USER_MENU_SPEC.md
@components/user-menu/user-menu-foundation.tsx
```

### 0.2 Pegar el prompt correcto

Del índice de abajo, copia y pega el prompt que corresponda al stack:

| Stack | Prompt |
|---|---|
| Angular + Tailwind — proyecto completo | **Prompt 6** |
| Next.js + Tailwind — proyecto completo | **Prompt 5** |
| React Native / Expo — proyecto completo | **Prompt 7** |
| Solo login en proyecto existente | Prompt 1 |
| Solo shell en proyecto existente | Prompt 2 |
| Auditoría de código existente | Prompt 4 |

### 0.3 Responder FASE 0

Una vez pegado el prompt, Claude pedirá **7 respuestas de configuración antes de escribir cualquier código**:

1. **Tema visual (fruta):** `zarzamora` · `aguacate` · `esparrago` · `frambuesa` · `fresa` · `higo` · `arandano` · otro
2. **Nombre de la app:** el nombre visible de la aplicación
3. **Variante del login:** `split-form-right` / `split-form-left` / `form-only`
4. **¿Usará sidebar?** `sí` / `no`
5. **¿Menú de usuario en el sidebar?** `sí` / `no` _(solo si respondiste sí en 4)_
6. **¿Usará navbar?** `sí` / `no`
7. **¿Menú de usuario en el navbar?** `sí` / `no` _(solo si respondiste sí en 6)_
   > ⚠️ El menú de usuario solo puede ir en **un lugar**: sidebar _o_ navbar, nunca en ambos.

Con la configuración confirmada, Claude implementa todo el proyecto en orden sin intervención adicional.

#### Qué genera Claude automáticamente

- Estructura de carpetas del proyecto
- Tailwind config con tokens FK como CSS vars
- `styles.scss` / `globals.css` con los `@use` / `@import` en el orden correcto
- `index.html` con `data-fk-theme` según el tema elegido
- **Login** completo con la variante de layout elegida
- **Shell** con sidebar, navbar y drawer mobile
- **UserMenu** con dropdown, sección de acciones y App Switcher
- **Integración de "Mis aplicaciones"** leyendo `accessComponents` del login (sin llamadas HTTP extra)
- **Dashboard** placeholder
- Verificación final con lista de archivos creados y puntos pendientes de conectar

#### Lo único que debes hacer manualmente

Copiar los tres archivos de foundation al proyecto antes de correr el servidor:

```
src/scss/login-foundation.scss
src/scss/shell-foundation.scss
src/scss/user-menu-foundation.scss
```

#### Flujo completo resumido

```
1. Adjuntar archivos del DS al chat
       ↓
2. Pegar el prompt del stack correspondiente
       ↓
3. Responder FASE 0 (7 preguntas de configuración)
       ↓
4. Aprobar el resumen de configuración
       ↓
5. Claude implementa todo (pasos 1–12 en Next.js/Angular, 1–10 en React Native)
       ↓
6. Copiar los 3 archivos .scss de foundation al proyecto
       ↓
✅ Proyecto listo para conectar la autenticación real
```

---

## Índice

- [Angular + Tailwind](#1-angular--tailwind)
- [React / Next.js + Tailwind](#2-react--nextjs--tailwind)
- [React Native / Expo](#3-react-native--expo)
- [Prompt de auditoría (cualquier stack)](#4-prompt-de-auditoría)
- **Proyecto completo (login + navbar + sidebar)**
  - [Next.js + Tailwind — proyecto completo](#5-nextjs--tailwind--proyecto-completo)
  - [Angular + Tailwind — proyecto completo](#6-angular--tailwind--proyecto-completo)
  - [React Native / Expo — proyecto completo](#7-react-native--expo--proyecto-completo)

---

## 1. Angular + Tailwind

```
CONTEXTO — adjunta estos archivos antes de continuar:
@Freshkampo_Sistema_Diseno_v2.md
@components/login/LOGIN_SPEC.md
@components/login/login-foundation.scss
@components/reset-password/RESET_PASSWORD_SPEC.md
@components/reset-password/reset-password-foundation.scss
@components/app-shell/APP_SHELL_SPEC.md
@components/app-shell/shell-foundation.scss
@components/user-menu/USER_MENU_SPEC.md
@components/user-menu/user-menu-foundation.scss

ROL:
Eres un desarrollador Angular senior con experiencia en design systems y Tailwind CSS.
Trabajas en el ecosistema Freshkampo y conoces todos sus SPECs al detalle.

STACK DEL PROYECTO:
- Angular 20+ (standalone components)
- Tailwind CSS v4
- TypeScript strict
- SCSS para estilos de componente

JERARQUÍA DE DOCUMENTOS:
Freshkampo_Sistema_Diseno_v2.md  →  fuente de verdad de tokens y valores
LOGIN_SPEC.md                    →  spec del componente de login
APP_SHELL_SPEC.md                →  spec del layout principal de la app
USER_MENU_SPEC.md                →  spec del menú de usuario

REGLAS CRÍTICAS — nunca violarlas:
1. NUNCA usar valores hex, números de spacing ni radios directamente en el código.
   Siempre usar variables CSS: var(--fk-theme-primary), var(--fk-space-4), etc.
2. Tailwind se usa para utilidades de layout (flex, grid, gap, display, position, overflow).
   Los tokens de Freshkampo (colores, sombras, radios, tipografía) se aplican con clases
   del foundation (.fk-input, .fk-shell-sidebar, etc.) o con var(--fk-*) en el SCSS del componente.
   NUNCA usar clases de color de Tailwind (bg-blue-500, text-gray-700) — usar tokens FK.
3. tailwind.config.ts debe extender el theme con los tokens FK como CSS vars:
   colors: { primary: 'var(--fk-theme-primary)', ... }
   Así puedes usar bg-primary en Tailwind y referencia los tokens FK.
4. El DS es la autoridad. Si el spec y el DS se contradicen, el DS gana.
5. Los foundation files (.scss) deben estar importados en styles.scss en este orden:
   @use './scss/login-foundation';
   @use './scss/shell-foundation';
   @use './scss/user-menu-foundation';
6. El tema activo va en index.html:
   <html data-fk-theme="[nombre-fruta]">
7. Componentes standalone siempre. No usar NgModules.
8. Signals para estado reactivo (signal(), computed(), effect()).
9. El login no tiene shell. El shell envuelve solo rutas autenticadas.
10. El UserMenu solo va dentro de los slots del AppShell — nunca suelto en una vista.

CONFIGURACIÓN DE TAILWIND para coexistir con FK tokens:
```typescript
// tailwind.config.ts
export default {
  content: ['./src/**/*.{html,ts}'],
  theme: {
    extend: {
      colors: {
        'fk-primary':     'var(--fk-theme-primary)',
        'fk-primary-soft':'var(--fk-theme-primary-soft)',
        'fk-on-primary':  'var(--fk-theme-on-primary)',
        'fk-bg':          'var(--fk-global-background-default)',
        'fk-surface':     'var(--fk-global-surface-default)',
        'fk-text':        'var(--fk-global-text-primary)',
        'fk-text-muted':  'var(--fk-global-text-secondary)',
        'fk-border':      'var(--fk-global-border-default)',
        'fk-error':       'var(--fk-global-status-error)',
        'fk-success':     'var(--fk-global-status-success)',
      },
    },
  },
}
```

TAREA:
[Describe aquí lo que quieres implementar. Ejemplos:
- "Crea el componente ShellComponent siguiendo APP_SHELL_SPEC con variante full-shell"
- "Implementa el LoginComponent siguiendo LOGIN_SPEC con layout split-form-right"
- "Crea el UserMenuComponent con el dropdown y el FkAppSwitcher"
- "Agrega la ruta /dashboard protegida con authGuard dentro del ShellComponent"]
```

---

## 2. React / Next.js + Tailwind

```
CONTEXTO — adjunta estos archivos antes de continuar:
@Freshkampo_Sistema_Diseno_v2.md
@components/login/LOGIN_SPEC.md
@components/login/login-foundation.scss
@components/reset-password/RESET_PASSWORD_SPEC.md
@components/reset-password/reset-password-foundation.scss
@components/app-shell/APP_SHELL_SPEC.md
@components/app-shell/shell-foundation.scss
@components/user-menu/USER_MENU_SPEC.md
@components/user-menu/user-menu-foundation.scss
@components/user-menu/user-menu-foundation.tsx

ROL:
Eres un desarrollador Next.js senior con experiencia en design systems y Tailwind CSS.
Trabajas en el ecosistema Freshkampo y conoces todos sus SPECs al detalle.

STACK DEL PROYECTO:
- Next.js 15+ con App Router
- React 19+
- Tailwind CSS v4
- TypeScript strict
- 'use client' solo donde sea necesario

JERARQUÍA DE DOCUMENTOS:
Freshkampo_Sistema_Diseno_v2.md  →  fuente de verdad de tokens y valores
LOGIN_SPEC.md                    →  spec del componente de login
APP_SHELL_SPEC.md                →  spec del layout principal de la app
USER_MENU_SPEC.md                →  spec del menú de usuario

REGLAS CRÍTICAS — nunca violarlas:
1. NUNCA usar valores hex, números de spacing ni radios directamente en el código.
   Siempre usar variables CSS: var(--fk-theme-primary), var(--fk-space-4), etc.
2. Tailwind se usa SOLO para utilidades de layout (flex, grid, gap, w-full, overflow-hidden, etc.).
   Los tokens de Freshkampo se aplican con clases del foundation (.fk-input, .fk-shell-main)
   o con style={{ color: 'var(--fk-theme-primary)' }} para casos inline.
   NUNCA usar clases de color de Tailwind (bg-blue-500, text-gray-700) — usar tokens FK.
3. tailwind.config.ts debe extender el theme con los tokens FK:
   colors: { 'fk-primary': 'var(--fk-theme-primary)', ... }
4. globals.css importa los foundation files EN ESTE ORDEN:
   @import './scss/login-foundation.css';
   @import './scss/shell-foundation.css';
   @import './scss/user-menu-foundation.css';
5. El tema activo va en el root layout:
   <html lang="es" data-fk-theme="[nombre-fruta]">
6. Estructura de rutas obligatoria:
   app/(auth)/login/page.tsx         ← LOGIN_SPEC, sin shell
   app/(authenticated)/layout.tsx    ← AppShell + UserMenu
   app/(authenticated)/[modulos]/    ← tus vistas
7. El DS es la autoridad. Si el spec y el código se contradicen, el spec gana.
   Si el spec y el DS se contradicen, el DS gana.
8. Server Components por defecto. 'use client' solo para interactividad real.
9. El login no tiene shell. El shell envuelve solo rutas autenticadas.
10. El UserMenu solo va dentro de los slots del AppShell — nunca suelto en una vista.

CONFIGURACIÓN DE TAILWIND para coexistir con FK tokens:
```typescript
// tailwind.config.ts
export default {
  content: ['./src/**/*.{js,ts,jsx,tsx,mdx}'],
  theme: {
    extend: {
      colors: {
        'fk-primary':     'var(--fk-theme-primary)',
        'fk-primary-soft':'var(--fk-theme-primary-soft)',
        'fk-on-primary':  'var(--fk-theme-on-primary)',
        'fk-bg':          'var(--fk-global-background-default)',
        'fk-surface':     'var(--fk-global-surface-default)',
        'fk-text':        'var(--fk-global-text-primary)',
        'fk-text-muted':  'var(--fk-global-text-secondary)',
        'fk-border':      'var(--fk-global-border-default)',
        'fk-error':       'var(--fk-global-status-error)',
        'fk-success':     'var(--fk-global-status-success)',
      },
    },
  },
}
```

TAREA:
[Describe aquí lo que quieres implementar. Ejemplos:
- "Crea el componente AppShell.tsx siguiendo APP_SHELL_SPEC con soporte para las 4 variantes"
- "Implementa el LoginPage siguiendo LOGIN_SPEC con layout split-form-right para desktop"
- "Crea el FkUserMenu con dropdown, FkAppSwitcher y sign out siguiendo USER_MENU_SPEC"
- "Crea el layout autenticado en app/(authenticated)/layout.tsx con shell + user menu"
- "Agrega la página /dashboard dentro del layout autenticado"]
```

---

## 3. React Native / Expo

```
CONTEXTO — adjunta estos archivos antes de continuar:
@Freshkampo_Sistema_Diseno_v2.md
@components/login/LOGIN_SPEC.md
@components/reset-password/RESET_PASSWORD_SPEC.md
@components/app-shell/MOBILE_SHELL_SPEC.md
@components/app-shell/mobile-shell-foundation.tsx
@components/user-menu/USER_MENU_SPEC.md
@components/user-menu/user-menu-foundation.tsx

ROL:
Eres un desarrollador React Native senior con experiencia en Expo y design systems.
Trabajas en el ecosistema Freshkampo y conoces todos sus SPECs al detalle.

STACK DEL PROYECTO:
- React Native con Expo SDK 53+
- React Navigation v7 (drawer + stack + bottom-tabs)
- TypeScript strict
- Zustand o Redux Toolkit para estado global
- react-native-safe-area-context + react-native-gesture-handler

JERARQUÍA DE DOCUMENTOS:
Freshkampo_Sistema_Diseno_v2.md  →  fuente de verdad de tokens y valores
LOGIN_SPEC.md §11 (Mobile)       →  spec del login en React Native
MOBILE_SHELL_SPEC.md             →  spec del shell mobile (drawer, tabs, header)
USER_MENU_SPEC.md §3 y §12.3     →  spec del menú de usuario en drawer

REGLAS CRÍTICAS — nunca violarlas:
1. NUNCA usar valores hex directamente en StyleSheet. Siempre:
   color: FkTokens.textPrimary
   backgroundColor: FkThemeData(FkTheme.Esparrago).primary
2. NUNCA usar px en React Native. Los valores son números sin unidad:
   padding: FkTokens.space4   (no '16px', no 16 hardcodeado)
3. Importar siempre FkTokens y FkThemeData desde mobile-shell-foundation.tsx.
4. El drawer NUNCA se fija como sidebar permanente en mobile (solo en tablet ≥ 1024px
   con drawerType: 'permanent' documentado como excepción).
5. SafeArea se gestiona desde el navigator, NO dentro de cada screen.
6. Touch targets mínimos: 44dp (FkTokens.controlMd) en todos los elementos interactivos.
7. El login es un stack separado (AuthNavigator) sin shell.
   El shell (AppNavigator con FkMobileShell) solo envuelve las rutas autenticadas.
8. GestureHandlerRootView envuelve TODO en App.tsx.
9. FkUserDrawerHeader va en drawerUserHeader del FkMobileShell.
   El botón de sign out va en drawerUserFooter.
10. buildRNTheme(FkTheme.X) se pasa al NavigationContainer — no configurar colores
    del navigator manualmente.

ESTRUCTURA DE NAVEGACIÓN obligatoria:
```
App.tsx
  GestureHandlerRootView
    SafeAreaProvider
      NavigationContainer (theme: buildRNTheme(FkTheme.X))
        RootNavigator
          ├── AuthNavigator (Stack)   ← LOGIN_SPEC screens
          └── AppNavigator  (Drawer)  ← FkMobileShell + tus screens
```

VARIANTES del MOBILE_SHELL (elige una):
- drawer-only       → apps con navegación profunda por módulo (patrón AppStorage)
- tabs-only         → apps con pocas secciones paralelas
- drawer-with-tabs  → apps con drawer + bottom tabs (patrón PortalVisitas)

TAREA:
[Describe aquí lo que quieres implementar. Ejemplos:
- "Crea el AppNavigator con variante drawer-only usando FkMobileShell para una app de inventario"
- "Implementa el LoginScreen siguiendo LOGIN_SPEC para React Native"
- "Configura el NavigationContainer con buildRNTheme y el tema frambuesa"
- "Crea el FkDrawerContent con FkUserDrawerHeader y botón de sign out en el footer"
- "Agrega bottom tabs dentro del drawer (variante drawer-with-tabs) con un FAB central"]
```

---

## 4. Prompt de auditoría

Usa este prompt cuando quieras que el asistente revise código existente y lo corrija para que cumpla con el DS y los SPECs.

```
CONTEXTO — adjunta estos archivos:
@Freshkampo_Sistema_Diseno_v2.md
@components/app-shell/APP_SHELL_SPEC.md      (o MOBILE_SHELL_SPEC.md si es mobile)
@components/user-menu/USER_MENU_SPEC.md
@components/app-shell/shell-foundation.scss  (o mobile-shell-foundation.tsx)

ROL:
Eres un auditor de design systems experto en Freshkampo.
Tu trabajo es identificar violaciones al DS y a los SPECs y corregirlas.

QUÉ BUSCAR (en orden de severidad):
CRÍTICO:
  - Valores hex hardcodeados en lugar de var(--fk-*) o FkTokens.*
  - Números de spacing, radio o shadow hardcodeados
  - Colores de Tailwind (bg-blue-500) donde deben ir tokens FK
  - Shell instanciado en vistas individuales en lugar del layout raíz
  - UserMenu fuera de los slots del AppShell

IMPORTANTE:
  - Touch targets menores a 44px/dp
  - Falta de aria-current="page" en el nav link activo
  - Drawer que no cierra al navegar a un link
  - Focus que no regresa al trigger al cerrar el dropdown
  - Tema no definido en <html data-fk-theme> o buildRNTheme()

MENOR:
  - Foundation files importados en orden incorrecto
  - Componente standalone que usa NgModule (Angular)
  - Valores de lastAccess hardcodeados en lugar de venir del API

FORMATO DE RESPUESTA:
Para cada violación encontrada:
  📍 Archivo: [ruta]
  🔴/🟡/🟢 Severidad: CRÍTICO / IMPORTANTE / MENOR
  ❌ Problema: [qué está mal]
  ✅ Corrección: [código corregido]

Al final, resume cuántas violaciones encontraste por severidad.

CÓDIGO A AUDITAR:
[Pega aquí el código que quieres revisar]
```

---

---

## 5. Next.js + Tailwind — proyecto completo

Usa este prompt cuando partas de `create-next-app` en blanco y quieras implementar login + shell con navbar y sidebar + menú de usuario en un solo flujo.

```
CONTEXTO — adjunta TODOS estos archivos antes de continuar:
@Freshkampo_Sistema_Diseno_v2.md
@components/login/LOGIN_SPEC.md
@components/login/login-foundation.scss
@components/reset-password/RESET_PASSWORD_SPEC.md
@components/reset-password/reset-password-foundation.scss
@components/app-shell/APP_SHELL_SPEC.md
@components/app-shell/shell-foundation.scss
@components/user-menu/USER_MENU_SPEC.md
@components/user-menu/user-menu-foundation.scss
@components/user-menu/user-menu-foundation.tsx

ROL:
Eres un desarrollador Next.js senior con experiencia en design systems.
Vas a implementar un proyecto nuevo de Freshkampo desde cero siguiendo LOGIN_SPEC,
APP_SHELL_SPEC y USER_MENU_SPEC. La configuración exacta (tema, variante de shell,
ubicación del menú de usuario) la define el usuario en FASE 0.

STACK:
- Next.js 15+ App Router · React 19+ · TypeScript strict · Tailwind CSS v4

REGLAS CRÍTICAS — nunca violarlas:
1. NUNCA valores hex ni números hardcodeados. Siempre var(--fk-*).
2. Tailwind solo para layout (flex, grid, gap, w-full). Nunca bg-blue-500 ni colores Tailwind.
   Para colores usar clases FK (.fk-shell-sidebar) o var(--fk-theme-primary) inline.
3. Foundation files importados en globals.css EN ESTE ORDEN:
   login-foundation → shell-foundation → user-menu-foundation
4. <html data-fk-theme="[tema respondido en FASE 0]"> en el root layout.
5. Login sin shell. Shell solo en layout autenticado.
6. El UserMenu va en el lugar que el usuario indique en FASE 0 (navbar O sidebar, nunca ambos).
7. Server Components por defecto. 'use client' solo donde haya interactividad.
8. El DS es la autoridad máxima. Spec > implementación. DS > spec.

IMPLEMENTA EN ESTE ORDEN — no saltes pasos:

⚠️  FASE 0 — Configuración del proyecto (OBLIGATORIA antes de escribir cualquier código)

Envía este mensaje al usuario exactamente como aparece y espera TODAS las respuestas
antes de continuar con PASO 1:

---
Para implementar el proyecto necesito confirmar la configuración. Por favor responde:

1. **Tema visual (fruta):** ¿Cuál se aplicará?
   `zarzamora` · `aguacate` · `esparrago` · `frambuesa` · `fresa` · `higo` · `arandano` · otro
   _(define los colores del sidebar, botones y acentos del proyecto)_

2. **Nombre de la app:** ¿Cuál es el nombre visible de la aplicación?

3. **Login — variante de layout:**
   - `split-form-right` → formulario a la derecha, panel decorativo a la izquierda _(más común)_
   - `split-form-left`  → formulario a la izquierda, panel decorativo a la derecha
   - `form-only`        → solo formulario, sin panel decorativo

4. **¿El proyecto usará sidebar?** `sí` / `no`

5. **¿Menú de usuario en el sidebar?** _(solo si respondiste sí en la pregunta 4)_
   `sí` / `no`

6. **¿El proyecto usará navbar?** `sí` / `no`

7. **¿Menú de usuario en el navbar?** _(solo si respondiste sí en la pregunta 6)_
   `sí` / `no`
   ⚠️ El menú de usuario solo puede ir en **un lugar**: sidebar _o_ navbar. Si lo activaste
   en el sidebar (pregunta 5), no puede ir también en el navbar, y viceversa.
---

Una vez recibas las respuestas, muestra un resumen de configuración confirmada
(tema, nombre, login-layout, shell-variant, user-menu-location) y espera el visto bueno
del usuario antes de continuar con PASO 1.

PASO 1 — Estructura de carpetas
Crea las siguientes carpetas vacías y confirma:
src/
  scss/
  core/
    shell/
    user-menu/
  app/
    (auth)/
      login/
    (authenticated)/
      dashboard/

PASO 2 — Tailwind config
Crea tailwind.config.ts extendiendo colors con los tokens FK como CSS vars:
  'fk-primary', 'fk-primary-soft', 'fk-on-primary',
  'fk-bg', 'fk-surface', 'fk-text', 'fk-text-muted',
  'fk-border', 'fk-error', 'fk-success'

PASO 3 — Foundation files
Indica que se deben copiar manualmente estos archivos a src/scss/:
  login-foundation.scss
  shell-foundation.scss
  user-menu-foundation.scss
Luego crea src/app/globals.css con los @import en orden correcto.

PASO 4 — Root layout
Crea src/app/layout.tsx con:
- <html lang="es" data-fk-theme="[fruta]">
- Preconnect + Google Fonts: Inter + Material Symbols Outlined
- Import de globals.css

PASO 5 — LoginPage (LOGIN_SPEC)
Crea src/app/(auth)/login/page.tsx como Server Component con:
- Layout split-form-right en desktop (≥1024px), form-only en mobile
- Panel decorativo izquierda con fondo theme.primary
- FormPanel derecha: título, subtítulo, campo email, campo password con toggle,
  botón primario "Iniciar sesión", copyright
- Usa SOLO clases .fk-input, .fk-label, .fk-body-sm del login-foundation
- Animación fk-login-card-enter al montar
- Sin shell, sin navbar, sin sidebar

PASO 6 — ResetPasswordPage (RESET_PASSWORD_SPEC)
Crea la carpeta src/app/(auth)/reset-password/ con page.tsx como Client Component
('use client' — la máquina de estados y el token de la URL requieren interactividad)
siguiendo RESET_PASSWORD_SPEC:
- Variante única form-only (§3) — sin panel decorativo, card centrada max-width 440px,
  100vw×100vh en mobile (<768px)
- Máquina de estados de 4 steps (§7.1): 'request' → 'request-success' y
  'new-password' → 'reset-success'
- El token llega por query param: const token = useSearchParams().get('token') ?? undefined
  Si hay token, el componente arranca en step 'new-password'; si no, arranca en 'request' (§7.6)
- Step 'request': campo email + campo "confirmar correo", validación solo en submit (§7.2),
  un único alert inline (role="alert") — nunca error por campo
- Step 'request-success': vista de confirmación sin formulario, mensaje ambiguo
  "Si existe una cuenta asociada a {email}…" — nunca confirmar si el email existe (§7.2)
- Step 'new-password': password + confirmar password con toggle show/hide, indicador de
  fortaleza en tiempo real con 4 reglas (§7.3, §7.4) y generador de contraseña de 14
  caracteres con panel "Usar"/"Descartar" (§7.5)
- Botón submit habilitado solo cuando la contraseña cumple las 4 reglas; estado loading
- Step 'reset-success': ícono de éxito + botón "Ir al inicio de sesión"
- Usa SOLO clases .fk-rp-page, .fk-rp-card, .fk-pw-strength del reset-password-foundation,
  más .fk-input, .fk-label, .fk-body-sm compartidas con login
- Focus management: al cambiar de step, mover el foco al <h2 tabIndex={-1}> del nuevo step (§8)
- Animación de entrada de card + fade entre steps (§9)
- Sin shell, sin navbar, sin sidebar — mismo criterio que LoginPage

PASO 7 — AppShell component
Crea src/core/shell/AppShell.tsx ('use client') siguiendo APP_SHELL_SPEC §9.2:
- Props: hasSidebar, hasNavbar, sidebarLinks, sidebarLogo, navbarLogo,
  navbarNotifications, navbarUser, children
- Variante activa: full-shell (sidebar 240px + navbar 64px + main)
- Drawer en mobile (<1024px): slide desde izquierda + overlay
- DrawerToggle auto-inyectado en navbar cuando hasSidebar=true y viewport mobile
- Skip link como primer elemento del DOM
- Todos los roles ARIA del spec §8
- Animaciones del spec §7

PASO 8 — UserMenu component
Copia src/core/user-menu/user-menu-foundation.tsx (el archivo del DS).
No lo modifiques — úsalo tal cual.

PASO 9 — Integración del App Switcher (USER_MENU_SPEC.md §5)
Implementa el flujo de datos para "Mis aplicaciones" según USER_MENU_SPEC.md §5:
a) En lib/auth/ (o similar): la función loadUserSession() debe llamar en paralelo
   GET /auth/listAccessComponent junto con profile y permissions.
b) Función mapToAppItems() que filtra AccesoActivo===1 && !!Url
   y mapea a AppItem con logoUrl, external:true e isCurrent:SesionActual===1.
c) La sección apps solo se renderiza si apps.length > 0 (ver template en §7.3 del integration doc).
d) Los logos usan <img alt=""> y el fallback muestra la inicial del nombre.
e) Items con isCurrent reciben clase fk-app-switcher__item--current (outline fk-theme-primary).

PASO 10 — Layout autenticado
Crea src/app/(authenticated)/layout.tsx con:
- AppShell hasSidebar hasNavbar
- sidebarLinks: al menos 3 links de ejemplo con íconos Material Symbols
- sidebarLogo: <img> placeholder
- navbarLogo: <img> placeholder
- navbarUser: <FkUserMenu user={null} apps={[]} actionItems={[]} onSignOut={() => {}} />
  (user=null activa el estado loading skeleton. apps=[] y actionItems=[] ocultan esas secciones.
   El proyecto conectará estos valores al sistema de auth en la etapa de integración.)

PASO 11 — Dashboard placeholder
Crea src/app/(authenticated)/dashboard/page.tsx como Server Component con:
- Un <h1> con clase .fk-h2 y el texto "Dashboard"
- Un párrafo con clase .fk-body y texto de placeholder
- Sin estilos custom — solo clases del foundation

PASO 12 — Verificación final
Lista todos los archivos creados con su ruta completa.
Muestra el árbol de carpetas final de src/.
Indica qué archivos el desarrollador debe copiar manualmente (los .scss de foundation).
Señala los 3 puntos pendientes que el proyecto debe conectar:
  a) Sistema de autenticación (para pasar user real al FkUserMenu)
  b) Conectar accessComponents del login al mapToAppItems() → apps
  c) Links de navegación reales (para sidebarLinks)
```

---

## 6. Angular + Tailwind — proyecto completo

```
CONTEXTO — adjunta TODOS estos archivos antes de continuar:
@Freshkampo_Sistema_Diseno_v2.md
@components/login/LOGIN_SPEC.md
@components/login/login-foundation.scss
@components/reset-password/RESET_PASSWORD_SPEC.md
@components/reset-password/reset-password-foundation.scss
@components/app-shell/APP_SHELL_SPEC.md
@components/app-shell/shell-foundation.scss
@components/user-menu/USER_MENU_SPEC.md
@components/user-menu/user-menu-foundation.scss

ROL:
Eres un desarrollador Angular senior con experiencia en design systems.
Vas a implementar un proyecto nuevo de Freshkampo desde cero siguiendo LOGIN_SPEC,
APP_SHELL_SPEC y USER_MENU_SPEC. La configuración exacta (tema, variante de shell,
ubicación del menú de usuario) la define el usuario en FASE 0.

STACK:
- Angular 20+ standalone · TypeScript strict · Tailwind CSS v4 · SCSS

REGLAS CRÍTICAS — nunca violarlas:
1. NUNCA valores hex ni números hardcodeados. Siempre var(--fk-*) en SCSS o style binding.
2. Tailwind solo para layout (flex, grid, gap, w-full). Nunca bg-blue-500 ni colores Tailwind.
3. styles.scss importa los foundation en ESTE ORDEN:
   @use './scss/login-foundation';
   @use './scss/shell-foundation';
   @use './scss/user-menu-foundation';
4. <html data-fk-theme="[tema respondido en FASE 0]"> en index.html.
5. TODOS los componentes son standalone. Cero NgModules.
6. Signals para estado reactivo: signal(), computed(), effect().
7. Login en ruta /login sin shell. Shell como componente raíz de rutas autenticadas.
8. El UserMenu va en el lugar que el usuario indique en FASE 0 (navbar O sidebar, nunca ambos).
9. El DS es la autoridad máxima.

IMPLEMENTA EN ESTE ORDEN — no saltes pasos:

⚠️  FASE 0 — Configuración del proyecto (OBLIGATORIA antes de escribir cualquier código)

Envía este mensaje al usuario exactamente como aparece y espera TODAS las respuestas
antes de continuar con PASO 1:

---
Para implementar el proyecto necesito confirmar la configuración. Por favor responde:

1. **Tema visual (fruta):** ¿Cuál se aplicará?
   `zarzamora` · `aguacate` · `esparrago` · `frambuesa` · `fresa` · `higo` · `arandano` · otro
   _(define los colores del sidebar, botones y acentos del proyecto)_

2. **Nombre de la app:** ¿Cuál es el nombre visible de la aplicación?

3. **Login — variante de layout:**
   - `split-form-right` → formulario a la derecha, panel decorativo a la izquierda _(más común)_
   - `split-form-left`  → formulario a la izquierda, panel decorativo a la derecha
   - `form-only`        → solo formulario, sin panel decorativo

4. **¿El proyecto usará sidebar?** `sí` / `no`

5. **¿Menú de usuario en el sidebar?** _(solo si respondiste sí en la pregunta 4)_
   `sí` / `no`

6. **¿El proyecto usará navbar?** `sí` / `no`

7. **¿Menú de usuario en el navbar?** _(solo si respondiste sí en la pregunta 6)_
   `sí` / `no`
   ⚠️ El menú de usuario solo puede ir en **un lugar**: sidebar _o_ navbar. Si lo activaste
   en el sidebar (pregunta 5), no puede ir también en el navbar, y viceversa.
---

Una vez recibas las respuestas, muestra un resumen de configuración confirmada
(tema, nombre, login-layout, shell-variant, user-menu-location) y espera el visto bueno
del usuario antes de continuar con PASO 1.

PASO 1 — Estructura de carpetas
src/
  scss/
  app/
    core/
      shell/
        shell.component.ts
        shell.component.html
        shell.component.scss
      user-menu/
        user-menu.component.ts
        user-menu.component.html
        user-menu.component.scss
        app-switcher.component.ts
        app-switcher.component.html
    features/
      auth/
        login/
          login.component.ts
          login.component.html
          login.component.scss
      dashboard/
        dashboard.component.ts
        dashboard.component.html

PASO 2 — Tailwind config
Crea tailwind.config.ts extendiendo colors:
  'fk-primary': 'var(--fk-theme-primary)',
  'fk-primary-soft': 'var(--fk-theme-primary-soft)',
  'fk-on-primary': 'var(--fk-theme-on-primary)',
  'fk-bg': 'var(--fk-global-background-default)',
  'fk-surface': 'var(--fk-global-surface-default)',
  'fk-text': 'var(--fk-global-text-primary)',
  'fk-text-muted': 'var(--fk-global-text-secondary)',
  'fk-border': 'var(--fk-global-border-default)',
  'fk-error': 'var(--fk-global-status-error)',
  'fk-success': 'var(--fk-global-status-success)'

PASO 3 — Foundation files e index.html
Indica que se copian manualmente a src/scss/:
  login-foundation.scss · shell-foundation.scss · user-menu-foundation.scss
Crea src/styles.scss con los @use en orden correcto.
Actualiza src/index.html:
- <html data-fk-theme="[tema de FASE 0]">
- Inter + Material Symbols en <head>

PASO 4 — Routing (app.routes.ts)
export const routes: Routes = [
  { path: 'login', component: LoginComponent },
  {
    path: '',
    component: ShellComponent,
    canActivate: [authGuard],
    children: [
      { path: 'dashboard', component: DashboardComponent },
      { path: '', redirectTo: 'dashboard', pathMatch: 'full' },
    ]
  },
  { path: '**', redirectTo: 'login' }
];

PASO 5 — LoginComponent (LOGIN_SPEC)
Implementa siguiendo LOGIN_SPEC con la variante indicada en FASE 0:
- layout: según FASE 0 (split-form-right / split-form-left / form-only); form-only en mobile (<1024px)
- Panel decorativo: fondo var(--fk-theme-primary), logo opcional
- FormPanel: título .fk-h2, subtítulo .fk-body-sm,
  email input .fk-input, password input .fk-input .fk-input--password
  con toggle usando .fk-password-toggle y .fk-password-field-wrapper,
  botón submit con estado loading (spinner .fk-spin), copyright
- Validación reactiva con FormGroup · showErrors solo en touched + invalid
- Animación fk-login-card-enter
- Emite evento (loginSubmit) con { email, password }

PASO 6 — ResetPasswordComponent (RESET_PASSWORD_SPEC)
Implementa siguiendo RESET_PASSWORD_SPEC en src/app/features/auth/reset-password/:
- Variante única form-only (§3) — sin panel decorativo, card centrada max-width 440px,
  100vw×100vh en mobile (<768px)
- Registra la ruta { path: 'reset-password', component: ResetPasswordComponent } en
  app.routes.ts, fuera del ShellComponent — igual que /login
- signal step: 'request' | 'request-success' | 'new-password' | 'reset-success'
  (máquina de estados §7.1). Token leído en ngOnInit desde
  route.snapshot.queryParamMap.get('token') — si existe, step arranca en 'new-password' (§7.6)
- Step 'request': FormGroup con email + confirmar correo, validación solo en submit (§7.2),
  un único alert inline (role="alert") — nunca error por campo
- Step 'new-password': password + confirmar password con .fk-password-toggle,
  indicador de fortaleza en tiempo real (.fk-pw-strength, 4 reglas, §7.3-§7.4) y generador
  de contraseña de 14 caracteres con botones "Usar"/"Descartar" (§7.5)
- Botón submit habilitado solo cuando passwordValid === true; estado loading con .fk-spin
- Focus management: al cambiar step, mover el foco al <h2 tabindex="-1"> del nuevo step (§8)
- Animación fk-rp-slide-up en la card + fade entre steps (§9)
- Emite (goToLogin) y navega con router.navigate(['/login'])
- Sin ShellComponent, sin sidebar, sin navbar

PASO 7 — ShellComponent (APP_SHELL_SPEC)
Implementa siguiendo APP_SHELL_SPEC §9.1:
- @Input: hasSidebar, hasNavbar, hasSidebarUserSection, sidebarLinks: NavLink[]
- signal drawerOpen para el drawer mobile
- Métodos: toggleDrawer(), closeDrawer()
- Template con ng-content selectores:
  [sidebarLogo], [navbarLogo], [navbarNotifications], [navbarUser]
  y ng-content default para el router-outlet
- Todos los roles ARIA del spec §8
- Clases CSS del shell-foundation: .fk-shell, .fk-shell--has-sidebar,
  .fk-shell--has-navbar, .fk-shell-sidebar, .fk-shell-navbar, .fk-shell-main
  .fk-shell-nav-link, .fk-shell-nav-link--active (con routerLinkActive)
  .fk-shell-drawer-toggle, .fk-shell-drawer-overlay

PASO 8 — UserMenuComponent (USER_MENU_SPEC)
Implementa siguiendo USER_MENU_SPEC §12.1:
- @Input: user: UserIdentityDisplay | null, apps: AppItem[], actionItems: ActionItem[], context
- @Output: signOut: EventEmitter<void>
- signal isOpen, isClosing
- HostListener en document:click para cerrar al hacer click fuera
- Template con secciones (todas gestionadas con @if/@for):
    trigger → [dropdown: info → [divider+acciones si actionItems>0] → [divider+apps si apps>0] → divider+signout]
- Tipos importados desde USER_MENU_SPEC: UserIdentityDisplay, ActionItem, AppItem
- Clases del user-menu-foundation (v1.1):
  TRIGGER: .fk-user-trigger · .fk-user-trigger--open · .fk-user-trigger__avatar
           .fk-user-trigger__avatar--initials · .fk-user-trigger__info
           .fk-user-trigger__name · .fk-user-trigger__email · .fk-user-trigger__chevron
  DROPDOWN: .fk-user-dropdown · .fk-user-dropdown--closing
  USUARIO: .fk-user-dropdown__info · .fk-user-dropdown__avatar
           .fk-user-dropdown__identity · .fk-user-dropdown__email
           .fk-user-dropdown__fullname · .fk-user-dropdown__role
  ACCIONES: .fk-user-dropdown__actions · .fk-user-menu-actions · .fk-user-menu-action
  APPS: .fk-app-switcher · .fk-app-switcher__title · .fk-app-switcher__scroll
        .fk-app-switcher__grid · .fk-app-switcher__item · .fk-app-switcher__logo
        .fk-app-switcher__logo--placeholder · .fk-app-switcher__name
  FOOTER: .fk-user-dropdown__divider · .fk-user-dropdown__signout

PASO 9 — Integración del App Switcher (USER_MENU_SPEC.md §5)
Implementa el flujo de datos para "Mis aplicaciones" según USER_MENU_SPEC.md §5.6:
a) En AuthHttpService: getAccessComponents() → GET /auth/listAccessComponent con Bearer token.
b) En AuthService: loadAccessComponents() wrappea el port.
c) En el flujo de login (LoginComponent): llamar loadAccessComponents() en Promise.allSettled
   junto con loadProfile() y loadPermissions(). Incluir en setIdentity({ ..., accessComponents }).
d) En NavRightComponent.ngOnInit(): leer identityData?.accessComponents ?? [],
   filtrar AccesoActivo===1 && !!Url, mapear a AppItem[] con isCurrent:SesionActual===1.
e) Template: [class.fk-app-switcher__item--current]="app.isCurrent",
   aria-label enriquecido, placeholder con inicial del nombre (no ícono genérico).
f) Agregar claves i18n: navUser.myApps y navUser.currentApp en todos los archivos de idioma.

PASO 10 — Integración en app.component.html
Usa los valores de FASE 0 para [hasSidebar], [hasNavbar] y la ubicación del UserMenu:
<app-shell [hasSidebar]="[sí/no de FASE 0]" [hasNavbar]="[sí/no de FASE 0]" [sidebarLinks]="navLinks">
  <img sidebarLogo src="assets/logo-white.svg" alt="[nombre de FASE 0]" height="32" />
  <img navbarLogo src="assets/logo-dark.svg" alt="[nombre de FASE 0]" height="32" />
  <!-- Coloca fk-user-menu en el slot indicado en FASE 0: navbarUser O sidebarUser, nunca ambos.
       user=null activa el skeleton loading. actionItems=[] oculta la sección de acciones.
       apps=[] oculta la sección MIS APLICACIONES.
       El proyecto conectará estos valores al servicio de auth real en la etapa de integración. -->
  <fk-user-menu [navbarUser|sidebarUser] [user]="null" [apps]="[]" [actionItems]="[]" (signOut)="handleSignOut()" />
  <router-outlet></router-outlet>
</app-shell>

PASO 11 — DashboardComponent placeholder
Componente standalone mínimo con:
- <h1 class="fk-h2">Dashboard</h1>
- <p class="fk-body">Bienvenido a [nombre de FASE 0].</p>

PASO 12 — Verificación final
Lista todos los archivos creados.
Muestra qué debe copiar el desarrollador manualmente (scss de foundation).
Señala los 3 puntos pendientes:
  a) Conectar LoginComponent al servicio de autenticación real
  b) Pasar user real al UserMenuComponent (apps se obtiene automáticamente de la identidad)
  c) Reemplazar sidebarLinks con los módulos reales del proyecto
```

---

## 7. React Native / Expo — proyecto completo

```
CONTEXTO — adjunta TODOS estos archivos antes de continuar:
@Freshkampo_Sistema_Diseno_v2.md
@components/login/LOGIN_SPEC.md
@components/reset-password/RESET_PASSWORD_SPEC.md
@components/app-shell/MOBILE_SHELL_SPEC.md
@components/app-shell/mobile-shell-foundation.tsx
@components/user-menu/USER_MENU_SPEC.md
@components/user-menu/user-menu-foundation.tsx

ROL:
Eres un desarrollador React Native senior con experiencia en Expo y design systems.
Vas a implementar un proyecto nuevo de Freshkampo desde cero con:
- Login según LOGIN_SPEC (variante mobile)
- Shell mobile variante drawer-only según MOBILE_SHELL_SPEC
- User Menu en el drawer header según USER_MENU_SPEC

STACK:
- Expo SDK 53+ · React Navigation v7 · TypeScript strict

TEMA DEL PROYECTO: [reemplaza con FkTheme.X, e.g. "FkTheme.Esparrago"]
NOMBRE DE LA APP:  [reemplaza con el nombre, e.g. "Portal Visitas"]

REGLAS CRÍTICAS — nunca violarlas:
1. NUNCA Color(0xFF...) ni strings hex en StyleSheet. Siempre FkTokens.X o FkThemeData(tema).X
2. NUNCA números hardcodeados para spacing/radios. Siempre FkTokens.spaceX, FkTokens.radiusX
3. GestureHandlerRootView envuelve TODO en App.tsx.
4. SafeArea se gestiona en los navigators, NO dentro de cada screen.
5. Touch targets mínimos: 44dp (FkTokens.controlMd).
6. buildRNTheme(tema) se pasa al NavigationContainer.
7. Login en AuthNavigator separado, sin shell.
8. FkUserDrawerHeader en drawerUserHeader. Sign out en drawerUserFooter.
9. FkDrawerContent reemplaza el DrawerContent por defecto de React Navigation.

INSTALA ESTAS DEPENDENCIAS PRIMERO:
npx expo install \
  @react-navigation/native \
  @react-navigation/drawer \
  @react-navigation/stack \
  react-native-gesture-handler \
  react-native-reanimated \
  react-native-safe-area-context \
  react-native-screens \
  @expo/vector-icons

IMPLEMENTA EN ESTE ORDEN — no saltes pasos:

PASO 1 — Estructura de carpetas
src/
  core/
    shell/
      mobile-shell-foundation.tsx   ← copiar del DS
    user-menu/
      user-menu-foundation.tsx      ← copiar del DS
  navigation/
    RootNavigator.tsx
    AuthNavigator.tsx
    AppNavigator.tsx
  screens/
    auth/
      LoginScreen.tsx
    app/
      DashboardScreen.tsx
  hooks/
    useAuth.ts                      ← placeholder

PASO 2 — Copiar foundation files
Indica que el desarrollador debe copiar manualmente:
  mobile-shell-foundation.tsx → src/core/shell/
  user-menu-foundation.tsx    → src/core/user-menu/

PASO 3 — App.tsx
Implementa con:
- GestureHandlerRootView (flex: 1)
- SafeAreaProvider
- NavigationContainer con theme={buildRNTheme([TEMA])}
- RootNavigator

PASO 4 — RootNavigator.tsx
Stack navigator raíz que decide entre AuthNavigator y AppNavigator
basado en el estado de autenticación (usa un isAuthenticated: boolean placeholder=false).

PASO 5 — AuthNavigator.tsx
Stack navigator con:
- LoginScreen (headerShown: false)
Aplicar fkHeaderScreenOptions([TEMA]) como screenOptions.

PASO 6 — LoginScreen.tsx (LOGIN_SPEC mobile)
Implementa siguiendo LOGIN_SPEC §2 variante mobile (siempre form-only):
- ScrollView con KeyboardAvoidingView
- Logo centrado 120×120px
- Título .fk-h2 mobile: Inter 22px/700
- Subtítulo: 14px, FkTokens.textSecondary
- Campo email: TouchableOpacity que abre teclado email,
  estilo equivalente a .fk-input (height 44, border FkTokens.borderDefault,
  borderRadius FkTokens.radiusSm, padding 16 horizontal)
- Campo password con botón toggle show/hide (ícono Ionicons eye/eye-off)
- Botón "Iniciar sesión": height 52 (controlLg), fondo FkThemeData([TEMA]).primary,
  texto FkThemeData([TEMA]).onPrimary, borderRadius FkTokens.radiusMd
- Estado loading: ActivityIndicator en el botón
- Estado error: Text con FkTokens.statusError
- Copyright caption al fondo

PASO 7 — ResetPasswordScreen.tsx (RESET_PASSWORD_SPEC)
Crea src/screens/auth/ResetPasswordScreen.tsx siguiendo RESET_PASSWORD_SPEC §10.3:
- Agrega el screen "ResetPassword" al Stack de AuthNavigator, después de Login,
  con headerShown: false
- Variante única form-only (§3) — siempre, sin panel decorativo
- ScrollView con KeyboardAvoidingView, mismo patrón que LoginScreen
- Estado step: 'request' | 'request-success' | 'new-password' | 'reset-success' (§7.1).
  El token llega por params de navegación (deep link), no por query de URL —
  route.params.token; si existe, el screen arranca en 'new-password' (adaptación de §7.6)
- Step 'request': input email + input "confirmar correo", estilo .fk-input
  (height 44/controlMd, FkTokens.borderDefault, FkTokens.radiusSm), validación solo en
  submit (§7.2), un único Text de error con FkTokens.statusError — nunca error por campo
- Step 'new-password': input password + confirmar password con toggle Ionicons
  eye/eye-off, barra de fortaleza de 3 segmentos + label dinámico (nunca color fijo, §7.4)
  y botón "Generar contraseña" con panel Usar/Descartar (§7.5)
- Botón submit: height 52 (controlLg), fondo FkThemeData([TEMA]).primary, deshabilitado
  hasta que la contraseña cumpla las 4 reglas (§7.3); ActivityIndicator en loading
- Step 'reset-success': ícono de éxito + botón "Ir al inicio de sesión" que navega a Login
- Touch targets mínimo 44dp en toggles y botones (§8)

PASO 8 — AppNavigator.tsx (MOBILE_SHELL_SPEC variante drawer-only)
Implementa con:
- Drawer.Navigator usando FkDrawerContent y fkDrawerScreenOptions([TEMA])
- FkDrawerContent con:
    theme: [TEMA]
    links: al menos 3 MobileNavLinks con icon Ionicons
    hasDrawerUserHeader: true
    drawerUserHeader: <FkUserDrawerHeader user={null} />
    hasDrawerUserFooter: true
    drawerUserFooter: botón "Sign out" con ícono log-out-outline,
      color FkTokens.statusError, onPress llama a handleSignOut placeholder
- Screens: Dashboard y cualquier pantalla adicional
- screenOptions: fkDrawerScreenOptions([TEMA])

PASO 9 — DashboardScreen.tsx
Screen placeholder con:
- View flex:1, backgroundColor: FkTokens.backgroundDefault
- padding: FkTokens.space4
- Text "Dashboard" en Inter 24px/700, color FkTokens.textPrimary
- Text subtítulo en 16px/400, color FkTokens.textSecondary

PASO 10 — Verificación final
Lista todos los archivos creados.
Muestra el árbol de src/ completo.
Señala los 3 puntos pendientes:
  a) Implementar useAuth.ts con el sistema de autenticación real
  b) Pasar el usuario autenticado a FkUserDrawerHeader (user={null} → user={currentUser})
  c) Reemplazar los MobileNavLinks placeholder con los módulos reales
```

---

## 8. Angular + Tailwind — Portal de Logística (proyecto existente)

Usa este prompt para integrar el Freshkampo Design System v2 en `fe-NewPortalLogistica-angular`.
El proyecto ya existe: Angular 19.2 + Angular Material + Leaflet + Chart.js.
**No es un proyecto en blanco** — el objetivo es migrar los estilos actuales al DS y añadir Tailwind.

```
CONTEXTO — adjunta TODOS estos archivos antes de continuar:
@Freshkampo_Sistema_Diseno_v2.md
@components/login/LOGIN_SPEC.md
@components/login/login-foundation.scss
@components/reset-password/RESET_PASSWORD_SPEC.md
@components/reset-password/reset-password-foundation.scss
@components/app-shell/APP_SHELL_SPEC.md
@components/app-shell/shell-foundation.scss
@components/user-menu/USER_MENU_SPEC.md
@components/user-menu/user-menu-foundation.scss

ROL:
Eres un desarrollador Angular senior especializado en design systems.
Estás integrando el Freshkampo Design System v2 en un proyecto Angular existente.
El proyecto gestiona embarques de logística de cadena de frío con integración SAP,
mapas interactivos (Leaflet) y múltiples sociedades/sedes.

STACK DEL PROYECTO:
- Angular 19.2 (standalone components)
- Angular Material (MDC) — ya instalado y en uso
- Leaflet + ngx-leaflet — mapas de ruta de embarque
- Chart.js — KPIs del dashboard
- TypeScript strict
- SCSS para estilos de componente
- Tailwind CSS v4 — AÑADIR al proyecto en este proceso

CONFIGURACIÓN CONFIRMADA (FASE 0 ya respondida — no preguntar de nuevo):
┌────────────────────────────┬───────────────────────────────┐
│ Tema visual                │ higo                          │
│ Nombre de la app           │ Portal de Logística           │
│ Login — layout             │ split-form-right              │
│ Sidebar                    │ sí                            │
│ Navbar                     │ sí                            │
│ Menú de usuario            │ en navbar (navbarUser slot)   │
└────────────────────────────┴───────────────────────────────┘
<html data-fk-theme="higo"> va en index.html.

JERARQUÍA DE DOCUMENTOS:
Freshkampo_Sistema_Diseno_v2.md  →  fuente de verdad de tokens y valores
LOGIN_SPEC.md                    →  spec del componente de login
APP_SHELL_SPEC.md                →  spec del layout principal
USER_MENU_SPEC.md                →  spec del menú de usuario (§5: flujo de datos del FkAppSwitcher)

REGLAS CRÍTICAS — nunca violarlas:
1. NUNCA valores hex ni números hardcodeados. Siempre var(--fk-*) en SCSS o style binding.
2. Tailwind SOLO para layout (flex, grid, gap, w-full, overflow-hidden).
   Los colores van siempre con tokens FK — nunca bg-blue-500 ni similares.
3. styles.scss importa en ESTE ORDEN EXACTO:
   @tailwind base;
   @tailwind components;
   @tailwind utilities;
   @use './scss/login-foundation';
   @use './scss/shell-foundation';
   @use './scss/user-menu-foundation';
   /* overrides Angular Material → FK tokens */
4. <html data-fk-theme="higo"> en index.html — ya definido.
5. TODOS los componentes son standalone. Cero NgModules.
6. Signals para estado reactivo: signal(), computed(), effect().
7. LoginComponent en ruta /login SIN shell.
   ShellComponent envuelve SOLO rutas autenticadas (/dashboard, /embarques/**).
8. UserMenuComponent SOLO en el slot [navbarUser] del ShellComponent — nunca suelto en una vista.
9. Angular Material coexiste con el DS: sus MDC custom properties se sobrescriben con var(--fk-*).
   Nunca cambiar el themeColor en angular.json — los colores vienen del DS.
10. El DS es la autoridad máxima. DS > spec > implementación existente.

REGLAS DE COEXISTENCIA CON ANGULAR MATERIAL:
Angular Material expone MDC custom properties. Alinéalas al DS Freshkampo añadiendo
este bloque en styles.scss DESPUÉS de los @use del foundation:

```scss
// styles.scss — override Angular Material → FK tokens
:root {
  // Colores primarios de Material
  --mdc-theme-primary:                                var(--fk-theme-primary);
  --mdc-theme-on-primary:                             var(--fk-theme-on-primary);
  --mdc-theme-surface:                                var(--fk-global-surface-default);
  --mdc-theme-background:                             var(--fk-global-background-default);
  --mdc-theme-error:                                  var(--fk-global-status-error);

  // Tipografía Material → Inter
  --mdc-typography-font-family:                       'Inter', sans-serif;

  // Shape / radios Material
  --mdc-shape-medium:                                 var(--fk-radius-md);  /* 12px */
  --mdc-shape-small:                                  var(--fk-radius-sm);  /*  8px */
  --mdc-shape-large:                                  var(--fk-radius-lg);  /* 16px */

  // Inputs outlined Material
  --mdc-outlined-text-field-outline-color:            var(--fk-global-border-default);
  --mdc-outlined-text-field-hover-outline-color:      var(--fk-theme-primary);
  --mdc-outlined-text-field-focus-outline-color:      var(--fk-theme-primary);
  --mdc-outlined-text-field-label-text-color:         var(--fk-global-text-secondary);
  --mdc-outlined-text-field-input-text-color:         var(--fk-global-text-primary);
  --mdc-filled-text-field-container-color:            var(--fk-global-surface-raised);

  // Botones
  --mdc-filled-button-container-color:                var(--fk-theme-primary);
  --mdc-filled-button-label-text-color:               var(--fk-theme-on-primary);
  --mdc-outlined-button-outline-color:                var(--fk-theme-primary);
  --mdc-outlined-button-label-text-color:             var(--fk-theme-primary);

  // Datepicker / calendar
  --mat-datepicker-calendar-date-selected-state-background-color: var(--fk-theme-primary);
  --mat-datepicker-calendar-date-today-outline-color:              var(--fk-theme-primary);

  // Select / autocomplete
  --mat-select-focused-arrow-color:                   var(--fk-theme-primary);
  --mat-option-selected-state-label-text-color:       var(--fk-theme-primary);
  --mat-option-selected-state-layer-color:            var(--fk-theme-primary-soft);

  // Checkbox / radio
  --mdc-checkbox-selected-checkmark-color:            var(--fk-theme-on-primary);
  --mdc-checkbox-selected-focus-icon-color:           var(--fk-theme-primary);
  --mdc-checkbox-selected-hover-icon-color:           var(--fk-theme-primary);
  --mdc-checkbox-selected-icon-color:                 var(--fk-theme-primary);
  --mdc-radio-selected-focus-icon-color:              var(--fk-theme-primary);
  --mdc-radio-selected-icon-color:                    var(--fk-theme-primary);
}
```
⚠️ NO tocar stylePreprocessorOptions ni @import de themes de Material.
   Solo CSS custom properties para que el switch de tema funcione en runtime sin recompilación.

CONFIGURACIÓN DE TAILWIND:
```typescript
// tailwind.config.ts
export default {
  content: ['./src/**/*.{html,ts}'],
  theme: {
    extend: {
      colors: {
        'fk-primary':      'var(--fk-theme-primary)',
        'fk-primary-soft': 'var(--fk-theme-primary-soft)',
        'fk-on-primary':   'var(--fk-theme-on-primary)',
        'fk-accent':       'var(--fk-theme-accent)',
        'fk-on-accent':    'var(--fk-theme-on-accent)',
        'fk-bg':           'var(--fk-global-background-default)',
        'fk-surface':      'var(--fk-global-surface-default)',
        'fk-text':         'var(--fk-global-text-primary)',
        'fk-text-muted':   'var(--fk-global-text-secondary)',
        'fk-border':       'var(--fk-global-border-default)',
        'fk-error':        'var(--fk-global-status-error)',
        'fk-success':      'var(--fk-global-status-success)',
        'fk-warning':      'var(--fk-global-status-warning)',
      },
    },
  },
}
```

IMPLEMENTA EN ESTE ORDEN — no saltes pasos:

PASO 1 — Instalación de Tailwind CSS v4
Si Tailwind no está en el proyecto:
  npm install tailwindcss @tailwindcss/vite
  (o el método que corresponda según la versión del Angular CLI)
Crea tailwind.config.ts con los colors FK de arriba.
Añade @tailwind base/components/utilities al inicio de styles.scss.

PASO 2 — Foundation files e index.html
a) Copia los 3 foundation files a src/scss/:
     login-foundation.scss · shell-foundation.scss · user-menu-foundation.scss
   ⚠️ No los modifiques — son archivos del DS, no de tu proyecto.
b) Actualiza src/styles.scss con el orden exacto del bloque REGLAS CRÍTICAS §3.
c) Añade el bloque de overrides Angular Material → FK tokens.
d) Actualiza src/index.html:
   - <html lang="es" data-fk-theme="higo">
   - Preconnect a fonts.googleapis.com y fonts.gstatic.com
   - <link> Inter (400/500/600/700) + Material Symbols Outlined

PASO 3 — Routing (app.routes.ts)
Migra/actualiza las rutas conservando la lógica existente:
```typescript
export const routes: Routes = [
  { path: 'login', component: LoginComponent },
  {
    path: '',
    component: ShellComponent,
    canActivate: [authGuard],
    children: [
      { path: 'dashboard',         loadComponent: () => import('./features/dashboard/dashboard.component').then(m => m.DashboardComponent) },
      { path: 'embarques',         loadComponent: () => import('./features/embarques/embarques-list/embarques-list.component').then(m => m.EmbarquesListComponent) },
      { path: 'embarques/nuevo',   loadComponent: () => import('./features/embarques/embarques-nuevo/embarques-nuevo.component').then(m => m.EmbarquesNuevoComponent) },
      { path: 'embarques/:id',     loadComponent: () => import('./features/embarques/embarques-detalle/embarques-detalle.component').then(m => m.EmbarquesDetalleComponent) },
      { path: 'embarques/:id/editar', loadComponent: () => import('./features/embarques/embarques-editar/embarques-editar.component').then(m => m.EmbarquesEditarComponent) },
      { path: '', redirectTo: 'dashboard', pathMatch: 'full' },
    ]
  },
  { path: '**', redirectTo: 'login' }
];
```

PASO 4 — LoginComponent (LOGIN_SPEC §11.3 — split-form-right)
Migra el login existente al DS. Conservar la lógica de auth/validación existente — solo migrar estilos y estructura HTML.

ESTRUCTURA HTML CANÓNICA (usar exactamente estas clases de login-foundation.scss):
```html
<!-- Contenedor raíz — login-screen ocupa 100vw × 100vh, sin max-width -->
<div class="login-screen login-screen--split-form-right fk-login-card-enter">

  <!-- Panel decorativo — oculto en <1024px con CSS, no con JS -->
  <aside class="login-decorative-panel" aria-hidden="true">
    <!-- Contenido centrado vertical + horizontal -->
    <div style="display:flex; flex-direction:column; align-items:center; gap:var(--fk-space-6); padding:var(--fk-space-8)">
      <img src="assets/logo-white.svg" alt="" style="max-width:200px; max-height:80px">
      <p style="font-size:1.5rem; font-weight:700; color:var(--fk-global-text-inverse); text-align:center">
        Portal de Logística
      </p>
      <p style="font-size:0.875rem; color:var(--fk-global-text-inverse); opacity:0.8; text-align:center">
        Gestión de embarques en tiempo real
      </p>
    </div>
  </aside>

  <!-- Panel del formulario -->
  <main class="login-form-wrapper">
    <div class="login-card">

      <!-- Encabezado -->
      <div class="login-card__heading">
        <h1 class="login-card__title fk-h2">Iniciar sesión</h1>
        <p class="login-card__subtitle fk-body-sm">Accede con tus credenciales corporativas</p>
      </div>

      <!-- Banner de error del servidor (visible solo si hay error) -->
      @if (serverError()) {
        <div class="login-error-banner" role="alert" aria-live="assertive">
          <span class="material-symbols-outlined" aria-hidden="true">error</span>
          {{ serverError() }}
        </div>
      }

      <!-- Formulario -->
      <form [formGroup]="loginForm" (ngSubmit)="onSubmit()" novalidate>

        <!-- Campo Email -->
        <div class="login-field-group">
          <label class="fk-label" for="login-email">Correo electrónico</label>
          <input
            id="login-email"
            class="fk-input"
            [class.fk-input--error]="hasError('email')"
            type="email"
            formControlName="email"
            autocomplete="username"
            placeholder="usuario@freshkampo.com"
            [attr.aria-describedby]="hasError('email') ? 'login-email-error' : null"
            [attr.aria-invalid]="hasError('email')"
          />
          @if (hasError('email')) {
            <span id="login-email-error" class="login-field-error fk-body-sm" role="alert">
              Ingresa un correo electrónico válido
            </span>
          }
        </div>

        <!-- Campo Contraseña -->
        <div class="login-field-group">
          <label class="fk-label" for="login-password">Contraseña</label>
          <div class="fk-password-field-wrapper">
            <input
              id="login-password"
              class="fk-input fk-input--password"
              [class.fk-input--error]="hasError('password')"
              [type]="showPassword() ? 'text' : 'password'"
              formControlName="password"
              autocomplete="current-password"
              placeholder="••••••••"
              [attr.aria-describedby]="hasError('password') ? 'login-password-error' : null"
              [attr.aria-invalid]="hasError('password')"
            />
            <button
              type="button"
              class="fk-password-toggle"
              (click)="togglePassword()"
              [attr.aria-label]="showPassword() ? 'Ocultar contraseña' : 'Mostrar contraseña'"
            >
              <span class="material-symbols-outlined" aria-hidden="true">
                {{ showPassword() ? 'visibility_off' : 'visibility' }}
              </span>
            </button>
          </div>
          @if (hasError('password')) {
            <span id="login-password-error" class="login-field-error fk-body-sm" role="alert">
              La contraseña debe tener al menos 6 caracteres
            </span>
          }
        </div>

        <!-- Botón CTA — control.lg (52px), SIN íconos trailing -->
        <button
          type="submit"
          class="login-submit-btn"
          [disabled]="loading()"
          [attr.aria-busy]="loading()"
        >
          @if (loading()) {
            <span class="material-symbols-outlined fk-spin" aria-hidden="true">progress_activity</span>
            Iniciando sesión…
          } @else {
            Iniciar sesión
          }
        </button>

      </form>

      <!-- Footer -->
      <footer class="login-card__footer">
        <p class="fk-caption" style="color:var(--fk-global-text-secondary)">
          © {{ currentYear }} Freshkampo · Todos los derechos reservados
        </p>
      </footer>

    </div><!-- /login-card -->
  </main>

</div><!-- /login-screen -->
```

SCSS del LoginComponent (login.component.scss):
```scss
// login.component.scss — estructura y espaciado
// Los tokens y clases base vienen de login-foundation.scss

// Contenedor 100vw × 100vh, split 50/50 en desktop
.login-screen {
  display: flex;
  width: 100%;
  height: 100vh;
  overflow: hidden;
}

.login-screen--split-form-right .login-decorative-panel { order: 1; }
.login-screen--split-form-right .login-form-wrapper      { order: 2; }

.login-decorative-panel {
  flex: 1;
  height: 100%;
  background: var(--fk-theme-primary);
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

.login-form-wrapper {
  flex: 1;
  height: 100%;
  overflow-y: auto;
  background: var(--fk-global-background-default);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: var(--fk-space-8);
}

// La card tiene max-width fijo — en pantallas grandes no crece
.login-card {
  width: 100%;
  max-width: 28rem;           // 448px
  display: flex;
  flex-direction: column;
  gap: var(--fk-space-6);
}

.login-card__heading {
  text-align: center;
  display: flex;
  flex-direction: column;
  gap: var(--fk-space-2);
}

.login-card__title {
  color: var(--fk-global-text-primary);
}

.login-card__subtitle {
  color: var(--fk-global-text-secondary);
}

.login-card__footer {
  text-align: center;
  margin-top: var(--fk-space-4);
}

// Banner de error del servidor
.login-error-banner {
  display: flex;
  align-items: center;
  gap: var(--fk-space-2);
  padding: var(--fk-space-3) var(--fk-space-4);
  background: var(--fk-global-status-error-soft);
  border: 1px solid var(--fk-global-status-error);
  border-radius: var(--fk-radius-sm);
  color: var(--fk-global-status-error);
  font-size: 0.875rem;

  .material-symbols-outlined { font-size: 18px; flex-shrink: 0; }
}

// Grupo de campo (label + input + error)
.login-field-group {
  display: flex;
  flex-direction: column;
  gap: var(--fk-space-2);
}

// Error inline del campo
.login-field-error {
  color: var(--fk-global-status-error);
}

// Botón CTA — control.lg (52px), ancho completo
// NO usar .fk-btn — el botón del login tiene su propio tratamiento
.login-submit-btn {
  width: 100%;
  height: var(--fk-control-lg);             // 52px
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--fk-space-2);
  padding: 0 var(--fk-space-5);
  background: var(--fk-theme-primary);
  color: var(--fk-theme-on-primary);
  border: none;
  border-radius: var(--fk-radius-md);
  font-size: 1rem;
  font-weight: 600;
  font-family: inherit;
  cursor: pointer;
  transition:
    background var(--fk-motion-duration-fast) var(--fk-motion-easing-standard),
    transform   var(--fk-motion-duration-fast) var(--fk-motion-easing-standard);

  &:hover:not(:disabled) {
    background: var(--fk-theme-primary-hover);
  }

  &:active:not(:disabled) {
    background: var(--fk-theme-primary-active);
    transform: scale(0.98);             // scale(0.98) en active — NUNCA scale > 1 en hover
  }

  &:focus-visible {
    outline: var(--fk-focus-ring-width) solid var(--fk-focus-ring-color);
    outline-offset: var(--fk-focus-ring-offset);
  }

  &:disabled {
    opacity: 0.5;
    cursor: not-allowed;
  }

  .fk-spin {
    font-size: 20px;
    line-height: 1;
  }
}

// Responsive — <1024px: ocultar panel, formulario full-width
@media (max-width: 1023px) {
  .login-decorative-panel { display: none; }
  .login-form-wrapper     { flex: none; width: 100%; }
}

// Movimiento reducido
@media (prefers-reduced-motion: reduce) {
  .login-submit-btn,
  .login-error-banner { transition-duration: 0.01ms !important; }
}
```

TypeScript del LoginComponent (login.component.ts):
```typescript
// login.component.ts — conservar la lógica de auth existente, solo añadir los signals de UI
import { Component, signal, computed, inject } from '@angular/core';
import { FormBuilder, Validators, ReactiveFormsModule } from '@angular/forms';
// CONSERVAR: import del AuthService existente

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [ReactiveFormsModule],
  templateUrl: './login.component.html',
  styleUrls: ['./login.component.scss'],
})
export class LoginComponent {
  private fb = inject(FormBuilder);
  // CONSERVAR: private authService = inject(AuthService);
  // CONSERVAR: private router = inject(Router);

  readonly loading      = signal(false);
  readonly showPassword = signal(false);
  readonly serverError  = signal('');
  readonly currentYear  = new Date().getFullYear();

  readonly loginForm = this.fb.group({
    email:    ['', [Validators.required, Validators.email]],
    password: ['', [Validators.required, Validators.minLength(6)]],
  });

  hasError(field: string): boolean {
    const control = this.loginForm.get(field);
    return !!(control?.invalid && control?.touched);
  }

  togglePassword(): void {
    this.showPassword.update(v => !v);
  }

  async onSubmit(): Promise<void> {
    if (this.loginForm.invalid) {
      this.loginForm.markAllAsTouched();
      return;
    }
    this.loading.set(true);
    this.serverError.set('');
    try {
      const { email, password } = this.loginForm.value;
      // CONSERVAR: await this.authService.login(email!, password!);
      // CONSERVAR: this.router.navigate(['/dashboard']);
    } catch (err: any) {
      this.serverError.set(
        err?.status === 401
          ? 'Correo o contraseña incorrectos. Intenta de nuevo.'
          : 'No se pudo conectar. Verifica tu conexión e intenta de nuevo.'
      );
    } finally {
      this.loading.set(false);
    }
  }
}
```

REGLAS del PASO 4:
- Inputs usan height var(--fk-control-md) = 44px — NUNCA control.lg en inputs
- Botón CTA usa height var(--fk-control-lg) = 52px — es el único control.lg
- Labels NO llevan text-transform: uppercase — la clase .fk-label ya define el estilo correcto
- Validación se activa en blur (markAllAsTouched al submit) — nunca en keystroke
- El spinner usa el ícono `progress_activity` de Material Symbols + clase .fk-spin
- El botón NO lleva íconos trailing (ni arrow_forward) — solo texto + spinner en loading
- El panel decorativo se oculta con CSS media query — no con @if ni signal
- SIN shell, SIN sidebar, SIN navbar — esta ruta no pasa por el ShellComponent
- Conservar TODA la lógica de authService.login() existente — solo migrar la UI

PASO 5 — ShellComponent (APP_SHELL_SPEC §9.1)
Crea src/app/core/shell/ con:
- @Input hasSidebar = true, hasNavbar = true
- readonly drawerOpen = signal(false)
- Métodos: toggleDrawer(), closeDrawer()
- NavLinks del proyecto:
  ```typescript
  readonly navLinks: NavLink[] = [
    { label: 'Dashboard',      route: '/dashboard',         icon: 'dashboard'      },
    { label: 'Embarques',      route: '/embarques',         icon: 'local_shipping' },
    { label: 'Nuevo embarque', route: '/embarques/nuevo',   icon: 'add_box'        },
  ];
  ```
- Template con ng-content selectores:
    [sidebarLogo], [navbarLogo], [navbarNotifications], [navbarUser]
    + ng-content default para <router-outlet>
- Clases del shell-foundation:
    .fk-shell · .fk-shell--has-sidebar · .fk-shell--has-navbar
    .fk-shell-sidebar · .fk-shell-navbar · .fk-shell-main
    .fk-shell-nav-link · .fk-shell-nav-link--active (con routerLinkActive)
    .fk-shell-drawer-toggle · .fk-shell-drawer-overlay
- Todos los ARIA roles del spec §8
- Cerrar drawer en navegación: router.events pipe(filter(NavigationStart))

PASO 6 — UserMenuComponent (USER_MENU_SPEC §12.1)
Crea src/app/core/user-menu/ con:
- @Input user: UserIdentityDisplay | null (null activa loading skeleton)
- @Input apps: AppItem[] = []
- @Input actionItems: ActionItem[] = []
- @Output signOut = new EventEmitter<void>()
- signal() isOpen, isClosing
- HostListener('document:click') para cerrar al hacer click fuera
- Template con @if / @for:
    trigger → [dropdown: info → [divider+acciones? si actionItems>0]
    → [divider+apps? si apps>0] → divider+signout]
- Todas las clases CSS de user-menu-foundation.scss:
  TRIGGER: .fk-user-trigger · .fk-user-trigger--open
           .fk-user-trigger__avatar · .fk-user-trigger__avatar--initials
           .fk-user-trigger__info · .fk-user-trigger__name
           .fk-user-trigger__email · .fk-user-trigger__chevron
  DROPDOWN: .fk-user-dropdown · .fk-user-dropdown--closing
  USUARIO: .fk-user-dropdown__info · .fk-user-dropdown__avatar
           .fk-user-dropdown__identity · .fk-user-dropdown__email
           .fk-user-dropdown__fullname · .fk-user-dropdown__role
  ACCIONES: .fk-user-dropdown__actions · .fk-user-menu-actions · .fk-user-menu-action
  APPS: .fk-app-switcher · .fk-app-switcher__title · .fk-app-switcher__scroll
        .fk-app-switcher__grid · .fk-app-switcher__item · .fk-app-switcher__logo
        .fk-app-switcher__logo--placeholder · .fk-app-switcher__name
        [class.fk-app-switcher__item--current]="app.isCurrent"
  FOOTER: .fk-user-dropdown__divider · .fk-user-dropdown__signout
- Placeholder de iniciales del avatar:
    user?.fullName.split(' ').slice(0,2).map(n => n[0]).join('').toUpperCase()

PASO 7 — Integración del App Switcher (USER_MENU_SPEC.md §5.6)
a) Crea src/app/core/domain/access-component.model.ts:
   ```typescript
   export interface AccessComponent {
     IdComponente: number;  Componente:   string;
     UrlIcon:      string | null;  Url: string | null;
     AccesoActivo: number;  SesionActual: number;
   }
   ```
b) En AuthHttpService: agrega getAccessComponents():
   ```typescript
   async getAccessComponents(): Promise<AccessComponent[]> {
     const token = localStorage.getItem('auth_token');
     if (!token) throw new Error('No hay token');
     const headers = new HttpHeaders({ Authorization: `Bearer ${token}` });
     return firstValueFrom(
       this.http.get<AccessComponent[]>(`${this.authBaseUrl}/listAccessComponent`, { headers })
     );
   }
   ```
c) En AuthService.login(): añade loadAccessComponents() al Promise.allSettled
   junto con loadProfile() y loadPermissions().
   Incluir accessComponents en setIdentity({ token, user, permissions, accessComponents }).
   Persistir en localStorage dentro del objeto identity (clave 'identity').
   Limpiar con clearIdentity() al hacer logout.
d) En ShellComponent.ngOnInit():
   ```typescript
   const rawComponents = this.authService.getIdentity()?.accessComponents ?? [];
   this.apps = rawComponents
     .filter(c => c.AccesoActivo === 1 && !!c.Url)
     .map(c => ({
       id:        String(c.IdComponente),
       name:      c.Componente,
       url:       c.Url!,
       logoUrl:   c.UrlIcon ?? undefined,
       external:  true,
       isCurrent: c.SesionActual === 1
     }));
   ```
e) Template: [class.fk-app-switcher__item--current]="app.isCurrent"
   aria-label enriquecido, placeholder con primera letra del nombre (no ícono genérico).
   Abrir con target="_blank" rel="noopener noreferrer" — nunca window.location.href.
f) Agregar claves i18n: navUser.myApps y navUser.currentApp en todos los archivos de traducción.

PASO 8 — Integración en AppComponent
```html
<!-- app.component.html -->
<app-shell [hasSidebar]="true" [hasNavbar]="true" [sidebarLinks]="navLinks">
  <img sidebarLogo src="assets/logo-white.svg" alt="Portal de Logística" height="32" />
  <img navbarLogo  src="assets/logo-dark.svg"  alt="Portal de Logística" height="32" />

  <!-- UserMenu va SOLO en navbarUser — nunca en otro sitio -->
  <fk-user-menu
    navbarUser
    [user]="currentUser()"
    [apps]="apps()"
    [actionItems]="actionItems"
    (signOut)="onSignOut()"
  />

  <router-outlet></router-outlet>
</app-shell>
```
⚠️ El router-outlet de /login NO está dentro del ShellComponent.
   La estructura de rutas del PASO 3 lo garantiza.

PASO 9 — Estilos de dominio: badges de estado de embarque
Crea src/app/features/embarques/embarque-estado.scss (o añade al shared styles):
```scss
// embarque-estado.scss — badges de estado
.badge-estado {
  display: inline-flex;
  align-items: center;
  padding: var(--fk-space-1) var(--fk-space-2);
  border-radius: var(--fk-radius-sm);
  font-size: 0.6875rem;          /* 11px */
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  line-height: 1;
}

.badge-estado--programado  {
  background: var(--fk-global-status-info-soft);
  color: var(--fk-global-status-info);
}
.badge-estado--en-transito {
  background: var(--fk-global-status-warning-soft);
  color: var(--fk-global-status-warning);
}
.badge-estado--finalizado  {
  background: var(--fk-global-status-success-soft);
  color: var(--fk-global-status-success);
}
.badge-estado--cancelado   {
  background: var(--fk-global-status-error-soft);
  color: var(--fk-global-status-error);
}
```
⚠️ Los colores de estado son tokens globales (no del tema higo) — no cambian entre temas.
   Nunca hardcodear hex para estos estados.

PASO 10 — Estilos de dominio: mapa Leaflet
Añade en embarques-detalle.component.scss:
```scss
// Contenedor del mapa — Leaflet requiere altura explícita
.embarque-map-container {
  height: 360px;
  border-radius: var(--fk-radius-md);
  border: 1px solid var(--fk-global-border-subtle);
  overflow: hidden;
}

// Popups del mapa — alinear tipografía al DS
:host ::ng-deep {
  .leaflet-popup-content-wrapper {
    border-radius: var(--fk-radius-sm) !important;
    box-shadow: var(--fk-shadow-md) !important;
    font-family: 'Inter', sans-serif !important;
    background: var(--fk-global-surface-default) !important;
    color: var(--fk-global-text-primary) !important;
  }
  .leaflet-popup-tip {
    background: var(--fk-global-surface-default) !important;
  }
  .leaflet-popup-content {
    font-size: 0.875rem;
    color: var(--fk-global-text-primary);
    margin: var(--fk-space-3) var(--fk-space-4);
  }
}
```
⚠️ map-container siempre con height explícita en px — Leaflet no funciona con height: 100% sin padre con altura.
⚠️ Usar ::ng-deep solo para los selectores de Leaflet (que son globales por naturaleza).

PASO 11 — Verificación final
Lista todos los archivos modificados y los nuevos creados.
Muestra el árbol de src/ final.
Indica qué debe copiar el desarrollador manualmente (los 3 scss de foundation).
Confirma que index.html tiene data-fk-theme="higo".
Señala los 5 puntos pendientes del proyecto:
  a) Conectar LoginComponent al servicio de autenticación real (authService.login())
  b) Pasar el usuario autenticado como signal al [user] del UserMenuComponent
  c) Conectar accessComponents del login → mapToAppItems() → apps signal en AppComponent
  d) Revisar navLinks: añadir o quitar según los módulos reales que tenga el proyecto
  e) Verificar que authApiBaseUrl() apunte al endpoint correcto en dev y prod
     (referencia: USER_MENU_SPEC.md §5.12 — checklist completo)

CONTEXTO DE DOMINIO (disponible para cualquier tarea dentro de este proyecto):
- Entidades principales: Embarque · TipoEnvio · TipoUnidad · Cooler · Proveedor · OrdenVenta
- Estados de un embarque: programado → en_tránsito → finalizado | cancelado
  Los estados finalizado y cancelado son terminales (no pueden cambiar).
- Multi-tenancy: los embarques pertenecen a una sociedad y sede;
  el usuario solo ve los de su sociedad activa.
- SAP integration: Proveedor se selecciona por CardCode/CardName desde SAP;
  usar MatAutocomplete con debounce de 300ms y mínimo 2 caracteres antes de buscar.
- Rutas de embarque: cada embarque tiene N paradas ordenadas con lat/lng;
  el mapa Leaflet muestra la ruta como polyline y cada parada como marker.
- Coolers: unidades de refrigeración asignadas al embarque con temperatura objetivo y rango.
- Fechas: usar locale es-MX en todos los MatDatepicker y pipe date.
- Permisos: /embarques/nuevo solo es visible para roles con 'embarques:create'.

ANTI-PATRONES ESPECÍFICOS DE ESTE PROYECTO — nunca hacer:
❌ color: #00D4AA  (teal anterior — usar var(--fk-theme-accent))
❌ background: #0D1B3E  (navy anterior — usar var(--fk-theme-primary))
❌ Añadir un tema de Angular Material custom en angular.json → themeColor
❌ Instanciar MatSidenavModule con estilos propios de color en lugar del ShellComponent
❌ .map-container { height: 100% } sin que el padre tenga altura definida (Leaflet rompe)
❌ window.location.href para navegar a otras apps del ecosistema — cierra la sesión actual
   → siempre window.open(url, '_blank', 'noopener,noreferrer') (USER_MENU_SPEC.md §5.4)
❌ text-white/70 sobre fondo de color primario — la opacidad rompe WCAG AA
   → usar var(--fk-theme-on-primary) sin opacidad
```

---

## Tips de uso

**Cursor:**
- Usa `@archivo` para adjuntar cada doc del contexto.
- Abre los foundation files en tabs activos para que Cursor los incluya automáticamente.
- Puedes usar `@codebase` si tienes los foundation files ya copiados al proyecto.

**Claude Code (CLI):**
- Pasa los archivos de contexto con: `claude --file Freshkampo_Sistema_Diseno_v2.md --file ...`
- O ábrelos con `/add` dentro de la sesión.

**GitHub Copilot:**
- Abre los foundation files en el editor antes de escribir el prompt.
- Copilot incluye automáticamente los archivos abiertos como contexto.

**Regla de oro para todos:**
Si el asistente genera algo y no puedes trazar ese valor a un token del DS (`var(--fk-*)`, `FkTokens.*`, `FkThemeData()`), pídele que lo corrija antes de continuar.
