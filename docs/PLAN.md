# Plan de trabajo de los tableros (método de Fede)

Plan completo y prompts: doc 'Plan maestro' del proyecto Tableros Power BI en Claude.

Alcance actual (desde 2026-11-29): **solo Tablero Macro AR**. Energía y Elecciones quedan para después.
Decisiones: D1 (a) repo fuera de OneDrive · D2 (a) PBIP en el repo es la fuente de verdad · D3 (a) Apps Script.
Pendientes de decisión: D4 (reservas netas), D5 (PR #1), D6 (pbix Energía), D7 (borrados).

## Fase 0 — Preparar la computadora
- [x] 0.1 Git 2.56.1 y GitHub CLI 2.106.0 instalados; `gh auth status` = camilofiocca (2026-11-29)
- [ ] 0.2 Verificación en dos pasos en GitHub (hoy desactivada) — Camilo
- [ ] 0.3 Claude Desktop, pestaña Code — Camilo la abre cuando quiera
- [x] 0.4 Repo clonado en C:\Users\Usuario\Proyectos\tableros-ar (2026-11-29)
- [x] 0.5 CLAUDE.md global en C:\Users\Usuario\.claude\ (2026-11-29)
- [ ] 0.6 Modo de permisos Accept edits / Plan en Claude Code (al usar la pestaña Code)

## Fase 1 — Memoria del proyecto
- [x] 1.1 CLAUDE.md del repo con reglas y decisiones (2026-11-29)
- [x] 1.2 docs/PLAN.md con casillas (2026-11-29)
- [x] 1.3 CLAUDE.local.md en .gitignore (2026-11-29)

## Fase 2 — Ordenar el repo y los archivos
- [ ] 2.1 PR #1 Elecciones (D5) — fuera del alcance actual
- [x] 2.2 .gitignore revisado (credenciales, .env, *.pbix, .pbi/localSettings.json y cache.abf, CLAUDE.local.md); historial de todas las ramas sin claves ni tokens (2026-11-29)
- [ ] 2.3 Carpeta "03 Automatizacion GitHub" de OneDrive vs. repo — fuera del alcance actual
- [ ] 2.4 Limpieza de Macro: copias de "Tablero Macro AR*.pbix" en Descargas y clave JSON suelta (D7, con lista y OK)

## Fase 3 — Power BI como código (Macro)
- [ ] 3.1 Revisar si Macro cambió en la web después del 24/11; si cambió, bajar el .pbix
- [ ] 3.2 Tablero Macro AR como PBIP en powerbi/macro
- [ ] 3.3 Nueva regla de sincronización adoptada (CLAUDE.md, docs, instrucciones del proyecto)
- [ ] 3.4 scripts/powerbi/auditar_ayuda.py: auditoría de los "?" de Macro contra docs/ayuda_macro.json
- [ ] 3.x Energía y Elecciones como PBIP — pendiente (fuera del alcance actual)

## Fase 4 — Automatización confiable (Macro)
- [ ] 4.1 Disparador externo con Apps Script (token fine-grained creado por Camilo; vencimiento: …)
- [ ] 4.2 concurrency en el workflow (ya existe `group: tableros`, `cancel-in-progress: false`; revisar si alcanza)
- [ ] 4.3 Avisos de fallas: notificaciones de Actions por mail + chequeo de series clave en el ETL de Macro
- [ ] 4.4 Revisar Power BI web (8 refrescos diarios)

## Fase 5 — Backlog de Macro
- [ ] 5.3 Reservas netas según D4 (espera la decisión de Camilo) — con PR
- [ ] 5.4 Tres escalones de convertibilidad y "qué cambió esta semana" en el notebook — con PR
- [ ] 5.5 Compras del BCRA acumuladas contra la meta con el FMI — con PR
- [ ] 5.6 Boletín Mensual de Finanzas en "Datos y fuentes" (PBIP)
- [ ] 5.7 Medidas sin uso: Series atrasadas, Aviso fuentes, Color aviso fuentes
- [ ] 5.1, 5.2, 5.8 a 5.11 — Energía, Elecciones y Google Doc: fuera del alcance actual

## Fase 6 — Usos extra
- [ ] 6.1 a 6.5 — más adelante
