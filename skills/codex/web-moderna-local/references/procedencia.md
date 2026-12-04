# Procedencia y licencias

Versión propia: 1.0.0. Instantánea: 2026-11-18.

Basada en **Modern Web Guidance**, de GoogleChrome y sus colaboradores, con participación reconocida por upstream de los equipos Chrome, Edge, Firefox y MDN y de la comunidad web. No es un producto oficial ni una aprobación de esos equipos.

- Repositorio: https://github.com/GoogleChrome/modern-web-guidance
- Commit de referencia: `64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65`.
- Los enlaces de cada guía y `catalogo.json` identifican sus documentos de origen.
- Documentación de upstream: https://developer.chrome.com/docs/modern-web-guidance
- Según el README de esa revisión, la documentación y las guías son CC BY 4.0: https://creativecommons.org/licenses/by/4.0/ ; texto legal: https://creativecommons.org/licenses/by/4.0/legalcode . Las adaptaciones de `references/guides/` conservan esa licencia y atribución.
- Upstream atribuye partes de sus documentos a MDN Web Docs por Mozilla Contributors, W3C, WHATWG e IETF. Se conserva esa atribución en esta adaptación.
- Las instrucciones de SKILL.md y scripts/guias.py son una implementación local original, bajo Apache-2.0; ver LICENSE. No se copiaron los bundles JS ni el instalador de upstream.

## Cambios de esta adaptación

Selección de doce temas, reescritura resumida en español, búsqueda léxica bilingüe en Python estándar y eliminación de la ejecución de paquetes externos. No se reutilizaron la telemetría, instaladores, manifiestos de plugin, análisis de repositorios ni la skill chrome-extensions. Las guías locales evitan instrucciones de instalación, CDNs flotantes y promesas de soporte universal; incorporan límites explícitos para iframe, CSP, CORS y cargas opcionales.

Las guías no conservan las tablas de versiones mínimas ni las API experimentales del catálogo completo. Su vigencia debe verificarse cuando importe al proyecto. No se afirma una corrección exhaustiva de todo upstream.

Los enlaces son referencias: la consulta local no los abre ni descarga contenido. Las fuentes auxiliares de seguridad usadas para corregir la adaptación son:

- https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/srcdoc
- https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/blob
- https://developer.chrome.com/docs/extensions/how-to/security/sandboxing-eval

## Integridad y actualización

El SHA-256 de cada guía figura en catalogo.json. El script verifica todas antes de responder. El catálogo no está firmado; alguien con escritura sobre el catálogo y las guías puede sustituir ambos. No es un límite de seguridad contra un administrador local ni una atestación de origen. No existen descarga, actualización, ejecución remota ni registro automático de consultas en este componente.

Actualizar solo cuando el usuario solicite mantener esta skill: comparar fuentes, revisar cambios técnicos y licencias, editar la selección y regenerar sus hashes como parte de una revisión, volver a probar el script y validar la skill antes de sustituirla. No instalar dependencias de upstream para actualizar textos.
