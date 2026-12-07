# Skills

Respaldo de las skills presentes en la instalacion local de Codex actualizado al 7 de diciembre de 2026.

Total: **62 carpetas de skills**, incluyendo versiones conservadas en la cache de plugins.

## Estructura

- `skills/codex/`: skills personales y skills integradas de sistema (`.system`).
- `skills/agents/`: skills instaladas en el directorio global de agentes.
- `skills/plugins/`: skills de plugins, separadas por proveedor, paquete y version. La presencia en cache no garantiza que esten habilitadas.

## Uso

Para las skills personales, copia la carpeta completa que contiene `SKILL.md` a `~/.codex/skills/` o `~/.agents/skills/`. Revisa sus dependencias antes de ejecutar scripts.

Las skills de plugins y las integradas pueden depender de herramientas del producto que este repositorio no instala. Conserva la version apropiada; no instales simultaneamente variantes con el mismo nombre.

## Alcance y procedencia

Se incluyen instrucciones, scripts, referencias, plantillas y recursos auxiliares. Se excluyen caches, bytecode, entornos virtuales, logs y registros locales de instalacion o laminado. Las rutas personales en texto se sustituyeron por `/path/to/user`; las skills originales permanecen intactas.

`INVENTORY.json` enumera origen, versiones, exclusiones y archivos ajustados. `MANIFEST.sha256` permite comprobar los archivos publicados.

Cada skill conserva sus avisos y licencias disponibles. Este respaldo no concede una licencia adicional ni reemplaza las condiciones de sus autores. Los recursos de terceros conservan sus condiciones originales.

## Catalogo

| Skill | Origen | Carpeta |
| --- | --- | --- |
| create-statusline | codex | [skills/codex/.system/create-statusline](skills/codex/.system/create-statusline/SKILL.md) |
| imagegen | codex | [skills/codex/.system/imagegen](skills/codex/.system/imagegen/SKILL.md) |
| openai-docs | codex | [skills/codex/.system/openai-docs](skills/codex/.system/openai-docs/SKILL.md) |
| review-agent | codex | [skills/codex/.system/review-agent](skills/codex/.system/review-agent/SKILL.md) |
| skill-creator | codex | [skills/codex/.system/skill-creator](skills/codex/.system/skill-creator/SKILL.md) |
| skill-installer | codex | [skills/codex/.system/skill-installer](skills/codex/.system/skill-installer/SKILL.md) |
| auditar-seguridad-proyectos | codex | [skills/codex/auditar-seguridad-proyectos](skills/codex/auditar-seguridad-proyectos/SKILL.md) |
| freshkampo-design-system | codex | [skills/codex/freshkampo-design-system](skills/codex/freshkampo-design-system/SKILL.md) |
| web-moderna-local | codex | [skills/codex/web-moderna-local](skills/codex/web-moderna-local/SKILL.md) |
| 3d-print-designer | agents | [skills/agents/3d-print-designer](skills/agents/3d-print-designer/SKILL.md) |
| visualize | plugins | [skills/plugins/openai-bundled/visualize/1.0.114/skills/visualize](skills/plugins/openai-bundled/visualize/1.0.114/skills/visualize/SKILL.md) |
| outlook-calendar | plugins | [skills/plugins/openai-curated/outlook-calendar/11c74d6b/skills/outlook-calendar](skills/plugins/openai-curated/outlook-calendar/11c74d6b/skills/outlook-calendar/SKILL.md) |
| outlook-calendar-daily-brief | plugins | [skills/plugins/openai-curated/outlook-calendar/11c74d6b/skills/outlook-calendar-daily-brief](skills/plugins/openai-curated/outlook-calendar/11c74d6b/skills/outlook-calendar-daily-brief/SKILL.md) |
| outlook-calendar-free-up-time | plugins | [skills/plugins/openai-curated/outlook-calendar/11c74d6b/skills/outlook-calendar-free-up-time](skills/plugins/openai-curated/outlook-calendar/11c74d6b/skills/outlook-calendar-free-up-time/SKILL.md) |
| outlook-calendar-group-scheduler | plugins | [skills/plugins/openai-curated/outlook-calendar/11c74d6b/skills/outlook-calendar-group-scheduler](skills/plugins/openai-curated/outlook-calendar/11c74d6b/skills/outlook-calendar-group-scheduler/SKILL.md) |
| outlook-calendar-meeting-prep | plugins | [skills/plugins/openai-curated/outlook-calendar/11c74d6b/skills/outlook-calendar-meeting-prep](skills/plugins/openai-curated/outlook-calendar/11c74d6b/skills/outlook-calendar-meeting-prep/SKILL.md) |
| outlook-calendar-shared-calendars | plugins | [skills/plugins/openai-curated/outlook-calendar/11c74d6b/skills/outlook-calendar-shared-calendars](skills/plugins/openai-curated/outlook-calendar/11c74d6b/skills/outlook-calendar-shared-calendars/SKILL.md) |
| teams | plugins | [skills/plugins/openai-curated/teams/11c74d6b/skills/teams](skills/plugins/openai-curated/teams/11c74d6b/skills/teams/SKILL.md) |
| teams-channel-summarization | plugins | [skills/plugins/openai-curated/teams/11c74d6b/skills/teams-channel-summarization](skills/plugins/openai-curated/teams/11c74d6b/skills/teams-channel-summarization/SKILL.md) |
| teams-daily-digest | plugins | [skills/plugins/openai-curated/teams/11c74d6b/skills/teams-daily-digest](skills/plugins/openai-curated/teams/11c74d6b/skills/teams-daily-digest/SKILL.md) |
| teams-messages | plugins | [skills/plugins/openai-curated/teams/11c74d6b/skills/teams-messages](skills/plugins/openai-curated/teams/11c74d6b/skills/teams-messages/SKILL.md) |
| teams-notification-triage | plugins | [skills/plugins/openai-curated/teams/11c74d6b/skills/teams-notification-triage](skills/plugins/openai-curated/teams/11c74d6b/skills/teams-notification-triage/SKILL.md) |
| teams-planner-task-management | plugins | [skills/plugins/openai-curated/teams/11c74d6b/skills/teams-planner-task-management](skills/plugins/openai-curated/teams/11c74d6b/skills/teams-planner-task-management/SKILL.md) |
| teams-reply-drafting | plugins | [skills/plugins/openai-curated/teams/11c74d6b/skills/teams-reply-drafting](skills/plugins/openai-curated/teams/11c74d6b/skills/teams-reply-drafting/SKILL.md) |
| artifact-template-analytics-dashboard | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-analytics-dashboard](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-analytics-dashboard/SKILL.md) |
| artifact-template-business-review | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-business-review](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-business-review/SKILL.md) |
| artifact-template-design-report | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-design-report](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-design-report/SKILL.md) |
| artifact-template-experiment-analysis | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-experiment-analysis](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-experiment-analysis/SKILL.md) |
| artifact-template-financial-budget | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-financial-budget](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-financial-budget/SKILL.md) |
| artifact-template-investment-committee-memo | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-investment-committee-memo](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-investment-committee-memo/SKILL.md) |
| artifact-template-legal-memorandum | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-legal-memorandum](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-legal-memorandum/SKILL.md) |
| artifact-template-market-trends-report | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-market-trends-report](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-market-trends-report/SKILL.md) |
| artifact-template-minimal-letterhead | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-minimal-letterhead](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-minimal-letterhead/SKILL.md) |
| artifact-template-operating-calendar | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-operating-calendar](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-operating-calendar/SKILL.md) |
| artifact-template-operating-review | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-operating-review](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-operating-review/SKILL.md) |
| artifact-template-project-kickoff | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-project-kickoff](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-project-kickoff/SKILL.md) |
| artifact-template-project-tracker | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-project-tracker](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-project-tracker/SKILL.md) |
| artifact-template-sales-pipeline | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-sales-pipeline](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-sales-pipeline/SKILL.md) |
| artifact-template-simple-dark-mode | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-simple-dark-mode](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-simple-dark-mode/SKILL.md) |
| artifact-template-simple-light-mode | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-simple-light-mode](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-simple-light-mode/SKILL.md) |
| artifact-template-strategy-memorandum | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-strategy-memorandum](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-strategy-memorandum/SKILL.md) |
| artifact-template-system-design | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-system-design](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-system-design/SKILL.md) |
| artifact-template-team-alignment | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-team-alignment](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-team-alignment/SKILL.md) |
| artifact-template-three-statement-forecast | plugins | [skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-three-statement-forecast](skills/plugins/openai-curated-remote/openai-templates/0.1.1/skills/artifact-template-three-statement-forecast/SKILL.md) |
| maintain-space | plugins | [skills/plugins/openai-curated-remote/pages/0.1.26/skills/maintain-space](skills/plugins/openai-curated-remote/pages/0.1.26/skills/maintain-space/SKILL.md) |
| manage-schedules | plugins | [skills/plugins/openai-curated-remote/pages/0.1.26/skills/manage-schedules](skills/plugins/openai-curated-remote/pages/0.1.26/skills/manage-schedules/SKILL.md) |
| organize-space | plugins | [skills/plugins/openai-curated-remote/pages/0.1.26/skills/organize-space](skills/plugins/openai-curated-remote/pages/0.1.26/skills/organize-space/SKILL.md) |
| write-page | plugins | [skills/plugins/openai-curated-remote/pages/0.1.26/skills/write-page](skills/plugins/openai-curated-remote/pages/0.1.26/skills/write-page/SKILL.md) |
| plugin-management | plugins | [skills/plugins/openai-curated-remote/plugin-management/0.1.0/skills/plugin-management](skills/plugins/openai-curated-remote/plugin-management/0.1.0/skills/plugin-management/SKILL.md) |
| visualize | plugins | [skills/plugins/openai-curated-remote/visualize/1.0.109/skills/visualize](skills/plugins/openai-curated-remote/visualize/1.0.109/skills/visualize/SKILL.md) |
| create-pet | plugins | [skills/plugins/openai-curated-remote/work-pets/0.1.6/skills/create-pet](skills/plugins/openai-curated-remote/work-pets/0.1.6/skills/create-pet/SKILL.md) |
| pets | plugins | [skills/plugins/openai-curated-remote/work-pets/0.1.6/skills/pets](skills/plugins/openai-curated-remote/work-pets/0.1.6/skills/pets/SKILL.md) |
| update-pet | plugins | [skills/plugins/openai-curated-remote/work-pets/0.1.6/skills/update-pet](skills/plugins/openai-curated-remote/work-pets/0.1.6/skills/update-pet/SKILL.md) |
| documents | plugins | [skills/plugins/openai-primary-runtime/documents/26.1130.10127/skills/documents](skills/plugins/openai-primary-runtime/documents/26.1130.10127/skills/documents/SKILL.md) |
| pdf | plugins | [skills/plugins/openai-primary-runtime/pdf/26.1130.10127/skills/pdf](skills/plugins/openai-primary-runtime/pdf/26.1130.10127/skills/pdf/SKILL.md) |
| presentations | plugins | [skills/plugins/openai-primary-runtime/presentations/26.1130.10127/skills/presentations](skills/plugins/openai-primary-runtime/presentations/26.1130.10127/skills/presentations/SKILL.md) |
| excel-live-control | plugins | [skills/plugins/openai-primary-runtime/spreadsheets/26.1130.10127/skills/excel-live-control](skills/plugins/openai-primary-runtime/spreadsheets/26.1130.10127/skills/excel-live-control/SKILL.md) |
| spreadsheets | plugins | [skills/plugins/openai-primary-runtime/spreadsheets/26.1130.10127/skills/spreadsheets](skills/plugins/openai-primary-runtime/spreadsheets/26.1130.10127/skills/spreadsheets/SKILL.md) |
| template-creator | plugins | [skills/plugins/openai-primary-runtime/template-creator/26.1130.10127/skills/template-creator](skills/plugins/openai-primary-runtime/template-creator/26.1130.10127/skills/template-creator/SKILL.md) |
| visualize | plugins | [skills/plugins/openai-bundled/visualize/1.0.128/skills/visualize](skills/plugins/openai-bundled/visualize/1.0.128/skills/visualize/SKILL.md) |
| sites | plugins | [skills/plugins/openai-curated-remote/sites/1.2.3/skills/sites](skills/plugins/openai-curated-remote/sites/1.2.3/skills/sites/SKILL.md) |
| sites-remix | plugins | [skills/plugins/openai-curated-remote/sites/1.2.3/skills/sites-remix](skills/plugins/openai-curated-remote/sites/1.2.3/skills/sites-remix/SKILL.md) |
