# Plan de trabajo de los tableros (método de Fede)

Plan completo y prompts: doc 'Plan maestro' del proyecto Tableros Power BI en Claude.

Alcance actual (desde 2026-11-29): **solo Tablero Macro AR**. Energía y Elecciones quedan para después.
Decisiones: D1 (a) repo fuera de OneDrive · D2 (a) PBIP en el repo es la fuente de verdad · D3: disparador dentro de GitHub ("Reloj Macro"), sin Apps Script · D4 (2026-11-30): la tarjeta principal de convertibilidad muestra los tres escalones juntos (brutas, netas sin deuda de corto plazo, netas estrictas) · D7: borrados de Macro hechos con lista previa.
Pendientes de decisión: D5 (PR #1), D6 (pbix Energía).

## Fase 0 — Preparar la computadora
- [x] 0.1 Git 2.56.1 y GitHub CLI 2.106.0 instalados; `gh auth status` = camilofiocca (2026-11-29)
- [x] 0.2 Verificación en dos pasos en GitHub activada con app de autenticación; códigos de recuperación guardados por Camilo (2026-11-30)
- [ ] 0.3 Claude Desktop, pestaña Code — Camilo la abre cuando quiera
- [x] 0.4 Repo clonado en C:\Users\Usuario\Proyectos\tableros-ar (2026-11-29)
- [x] 0.5 CLAUDE.md global en C:\Users\Usuario\.claude\ (2026-11-29)
- [ ] 0.6 Modo de permisos Accept edits / Plan en Claude Code (al usar la pestaña Code)

## Fase 1 — Memoria del proyecto
- [x] 1.1 CLAUDE.md del repo con reglas y decisiones (2026-11-29)
- [x] 1.2 docs/PLAN.md con casillas (2026-11-29)
- [x] 1.3 CLAUDE.local.md en .gitignore (2026-11-29)

## Fase 2 — Ordenar el repo y los archivos
- [ ] 2.1 PR #1 Elecciones (D5): rama al día con main y conflictos resueltos (2026-12-09); falta el merge (OK de Camilo)
- [x] 2.2 .gitignore revisado (credenciales, .env, *.pbix, .pbi/localSettings.json y cache.abf, CLAUDE.local.md); historial de todas las ramas sin claves ni tokens (2026-11-29)
- [ ] 2.3 Carpeta "03 Automatizacion GitHub" de OneDrive vs. repo — fuera del alcance actual
- [x] 2.4 Limpieza de Macro (D7, con OK de Camilo): 6 copias de "Tablero Macro AR*.pbix" e instaladores de Descargas a la Papelera; la clave JSON ya no estaba en disco (se cerró su pestaña en el Bloc de notas) (2026-11-29)

## Fase 3 — Power BI como código (Macro)
- [x] 3.1 Macro en la web sin cambios de definición desde el 24/11 (comparado informe y modelo); .pbix de OneDrive reemplazado por la copia del 29/11, anterior en _respaldo (2026-11-29)
- [x] 3.2 Tablero Macro AR como PBIP en powerbi/macro: 14 páginas, 194 visuales, 16 tablas, 219 medidas (commit 613e8cb, 2026-11-29)
- [x] 3.3 Nueva regla de sincronización en CLAUDE.md y docs/README.md y en las instrucciones del proyecto en Claude (2026-11-30) (2026-11-29)
- [x] 3.4 scripts/powerbi/auditar_ayuda.py: 103/103 (con dat_aviso) "?" de Macro OK contra docs/ayuda_macro.json (2026-11-29)
- [x] 3.x Elecciones como PBIP en `powerbi/elecciones` (2026-12-09, en el PR #1; falta abrirlo en Desktop)
- [ ] 3.x Energía como PBIP — pendiente
- [x] Elecciones: 73 "?" de cinco partes (auditoría 73/73 OK) y página Glosario con 47 términos (2026-12-09, PR #1)
- [x] Elecciones: columnas que cortaban palabras y tarjetas de bancas cortadas en "Total del país" (5.10, 2026-12-09, PR #1)
- [ ] Elecciones: publicar en Power BI web (3.5) — después del merge, con la OK de Camilo

## Fase 4 — Automatización confiable (Macro)
- [ ] 4.1 Disparador: workflow "Reloj Macro" (probado el 29/11: disparó el ETL, esperó el resultado y terminó en verde) (dispara el ETL de Macro a las :07 y :37, 08:07–20:07, días hábiles); reemplaza la idea de Apps Script (2026-11-29). Plan B sin uso: proyecto de Apps Script "Disparador tableros" y token fine-grained "Disparador tableros" (vence 2027-11-29), que Camilo decidió conservar. Revisar el lunes 30/11 que haya 25 corridas.
  - Verificación lunes 2026-11-30: FALLÓ. GitHub no largó a tiempo la corrida programada del Reloj (cron 52 10,11,12 UTC): la única llegó a las 23:45 UTC (20:45 ART), fuera de horario, y no disparó nada. Tampoco hubo corridas del cron de actualizar.yml en todo el día. 0 de 25 ETL; planilla sin datos nuevos entre 01:46 y 20:49 (ETL a mano). Conclusión: cualquier arranque que dependa del schedule de GitHub no es confiable; hace falta un disparador externo (pendiente de decisión de Camilo).
  - 2026-12-08: tampoco arrancó a tiempo (la del lunes 7 llegó a las 21:05; la del martes 8 no llegó). Propuesta (rama `reloj-macro-encadenado`): el Reloj se relanza solo al terminar cada día con workflow_dispatch y espera la noche o el fin de semana en tramos; el cron queda de respaldo.
- [x] 4.2 concurrency por tablero (`tableros-macro`, `tableros-energia`, `tableros-ambos`), sin cortar corridas en curso; el Reloj Macro tiene su propio grupo (2026-11-29)
- [x] 4.3 Avisos de fallas (2026-11-29): control de calidad al final del ETL de Macro (falla si hay más de 3 series con error, si tc_mayorista, reservas, base_monetaria, dolar_mep o riesgo_pais tienen más de 7 días sin dato, o si faltan ipc_general o emae_desest) · mails de Actions activados (solo corridas fallidas) · el Reloj revisa los ETL que dispara y queda en rojo si alguno falla (las corridas del bot no avisan solas)
- [x] 4.4 Power BI web: refresco programado activo en Macro (próximo 30/11 8:30); sin cambios (2026-11-29)

## Fase 5 — Backlog de Macro
- [x] 5.3 Reservas netas según D4: tarjeta principal de Dólar con los tres escalones, lectura, Glosario, "?", nota del analista, texto del notebook y docs — PR #4 mergeado y publicado (2026-11-30)
- [x] 5.4 Tres escalones de convertibilidad y "qué cambió esta semana" en el notebook — PR #2 mergeado (906e6a6, 2026-11-30)
- [x] 5.5 Compras del BCRA (serie 78 de la API v4): ETL (PR #3) y visual en Monetario: tarjeta de compras del año y gráfico acumulado contra el piso de USD 10.000 M y la proyección alta de USD 17.000 M (PR #6, publicado 2026-11-30)
- [x] 5.6 Boletín Mensual de Finanzas en "Datos y fuentes" (PBIP) + "Cómo actualizar" al día (2026-11-29; publicado el 30/11)
- [x] 5.7 Aviso visible de fuentes atrasadas en Datos (tarjeta dat_aviso con Aviso fuentes y Color aviso fuentes, con su "?") (2026-11-29; publicado el 30/11)
- [x] 5.12 Mapa interactivo: filtro "Provincias a comparar", evolución por provincia y tabla con los 8 indicadores provinciales (PR #6, publicado 2026-11-30)
- [x] 5.13 Exportaciones e importaciones en líneas (PR #6, publicado 2026-11-30)
- [ ] 5.1, 5.2, 5.8 a 5.11 — Energía, Elecciones y Google Doc: fuera del alcance actual

## Publicación
- [x] 2026-11-30 Macro publicado desde el PBIP (Mi área de trabajo → Reemplazar); refresco web OK; .pbix de OneDrive reemplazado por la copia publicada (anterior en _respaldo) y duplicado de Descargas a la Papelera
- [x] 2026-11-30 (03:20) Respaldo en OneDrive al día con la publicación del PR #6 (sha256 578d27e5…); anterior en _respaldo "(antes del mapa interactivo 2026-11-30)"; copias de ETL y guion en 01 Macro AR actualizadas

- [x] 2026-11-30 Arreglo: los 13 segmentadores de fecha de Macro tenían guardado un rango fijo hasta el 11/11 (la web mostraba datos solo hasta esa fecha). Se quitó y la ventana por defecto es el botón "3 años" — PR #5 mergeado y publicado; vista personal de la web restablecida
- [ ] Revisar si Energía tiene el mismo rango fijo en sus segmentadores (cuando se retome Energía)

## Fase 6 — Usos extra
- [ ] 6.1 a 6.5 — más adelante
