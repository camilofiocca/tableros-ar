# tableros-ar

## Qué es
ETL, automatización y proyectos de Power BI de los tableros de Argentina de Camilo Fiocca:
Macro AR, Energía AR y Elecciones AR (este último sin publicar todavía; documentación en `docs/elecciones.md`).
Los notebooks bajan datos de APIs oficiales (INDEC/datos.gob.ar, BCRA API v4, ArgentinaDatos,
CAMMESA/SSPM, Secretaría de Energía, Secretaría de Finanzas, fuentes electorales) y escriben en
Google Sheets ("Macro AR - Datos limpios", "Energía AR - Datos limpios", "Elecciones AR - Datos limpios"). Power BI web lee esas
planillas (8 refrescos programados por día, lunes a viernes, licencia Pro).

## Estructura
- `notebooks/`: ETL de cada tablero (versión de referencia; Colab solo para mirar).
  Macro: `Tablero Macro AR - ETL v3.ipynb`. Energía: `Tablero Energia AR - ETL v2.1.ipynb`.
  Elecciones: `Tablero Elecciones AR - ETL v1.ipynb` (se genera desde `scripts/etl/elecciones_etl_fuente.py`).
- `scripts/etl/`: pasos auxiliares del ETL (`deuda_etl.py`, Boletín Mensual de Finanzas) y armado de la base electoral (`elecciones_*.py`).
- `data/elecciones/`: bases, reglas de espacios y mapa de Elecciones.
- `scripts/powerbi/`: scripts sobre los modelos de Power BI (filtro de fechas, auditoría de "?").
- `powerbi/<tablero>/`: proyecto PBIP (informe PBIR + modelo TMDL). Fuente de verdad del informe.
- `.github/workflows/actualizar.yml`: corridas programadas y manuales.
- `docs/`: README técnico, PLAN.md (casillas del plan), glosario, textos de ayuda (`ayuda_*.json`).

## Cómo se corre
- ETL en GitHub: Actions → "Actualizar tableros" → Run workflow. Input `tablero`: `ambos`, `macro`, `energia`, `elecciones`, `todos`.
  Desde la terminal: `gh workflow run actualizar.yml -f tablero=macro`.
- Horarios (UTC): Macro `7,37 11-22 * * 1-5` y `7 23 * * 1-5`; Energía `17 12,21 * * 1-5`; Elecciones `47 12 * * 1` (lunes 09:47 ART).
  Además, "Reloj Macro" (`.github/workflows/reloj-macro.yml` + `scripts/automatizacion/reloj_macro.sh`):
  arranca a la mañana y dispara el ETL de Macro con workflow_dispatch a las :07 y :37, de 08:07 a 20:07 ART,
  días hábiles (los cron solos llegan tarde o se saltean). Cada corrida cubre un día hábil en tramos encadenados
  y al final se relanza sola para el día hábil siguiente (el cron del Reloj queda solo de respaldo).
  Si un ETL disparado falla, el Reloj queda en rojo y llega el mail. Probarlo: Run workflow con "probar" tildado.
- La credencial de Google vive solo en el secreto `GOOGLE_SA_JSON` (cuenta de servicio
  `etl-tableros@tableros-ar.iam.gserviceaccount.com`).
- Copia de trabajo local: `C:\Users\Usuario\Proyectos\tableros-ar` (fuera de OneDrive).

## Reglas
- Trabajá sobre main. Los cambios que modifican números publicados van en rama + PR.
- Estos tableros están publicados: antes de cambiar un notebook, decime qué columnas u hojas
  de la planilla cambian.
- No escribas en las planillas reales para probar sin mi OK. Probá en local.
- No toques los cron del workflow sin preguntarme. Están en UTC y usan los minutos 7 y 37 a
  propósito (en la hora en punto GitHub posterga o saltea corridas).
- No subas sa.json ni credenciales. La clave vive solo en el secreto GOOGLE_SA_JSON.
- requirements: pandas>=2.2,<3 y numpy>=1.26,<2.3 (pandas 3 rompe la escritura en Sheets).
- Las constantes de reservas netas (swap China 18.000, deuda de corto plazo 6.000, piso de
  netas 5.000, NETAS_DESDE 2025-01-01) deben coincidir entre el notebook y las medidas DAX
  (`Swap con China (USD M)`, `Deuda de corto plazo (USD M)`, `Piso de netas para calcular (USD M)`).
- DAX: no usar fn ni id como nombres de variable.
- Medidas de "último dato": parten de `Fin del período` =
  `CALCULATE ( MAX ( Calendario[Fecha] ), REMOVEFILTERS ( Rangos[Rango] ) )`.
  Nunca `REMOVEFILTERS ( Rangos )` entero (tira también el filtro del segmentador de fechas).
- Segmentadores de fecha ("desde/hasta") sin rango guardado: la ventana por defecto la da el botón de período
  "3 años". Si un `*_periodo/visual.json` trae `startDate`/`endDate` o un `filter` con fechas, quitarlo antes del commit.
- Tablas mensuales se relacionan con `Calendario` por la columna oculta `'Año-Mes'`
  (muchos a muchos, filtro Calendario → tabla).
- Los "?" de cada visual tienen cinco partes: Qué es, Qué muestra, Cómo leerlo, Comparación,
  Fuente. Sin valores fijos. Si cambia una definición, actualizar el "?", el Glosario
  (tabla calculada `Glosario`, respaldo en `docs/glosario_macro.tmdl`) y docs/.
  En Elecciones, los "?" y el Glosario salen de `scripts/powerbi/elecciones_ayuda.py` y `elecciones_glosario.py`
  (referencia: `docs/ayuda_elecciones.json`).
- No uses "?" en nombres de archivo (Windows no los admite).
- No subas .pbix al repo; los PBIP sí (sin cache.abf ni localSettings.json).
- Publicar en Power BI web, mergear un PR, cambiar horarios o borrar algo: solo con mi OK.
- Antes de borrar archivos, datos u hojas, preguntame.
- Commits chicos con mensaje en castellano en una línea.

## Sincronización Power BI (desde 2026-11-29, D2)
- Para cambiar algo: editar el PBIP de `powerbi/<tablero>/` (en Desktop o con Claude), abrirlo en
  Power BI Desktop, revisar, commit y después publicar desde Desktop (Mi área de trabajo → Reemplazar).
- Si se editó en la web: bajar el .pbix, abrirlo en Desktop y "Guardar como" PBIP encima de
  `powerbi/<tablero>/`; revisar el diff y hacer commit "Trae cambios hechos en Power BI web: …".
- Nunca publicar desde un PBIP sin antes hacer pull.
- Los .pbix de OneDrive (`Tableros Argentina\0X ...`) quedan solo como respaldo de lo publicado.
- Elecciones sigue la misma regla desde 2026-12-09 (`powerbi/elecciones/`). `build_elecciones.py` regenera el
  proyecto desde cero y pisa los cambios hechos a mano: no correrlo encima sin revisar el diff.

## Decisiones tomadas
- 2026-11-20 Cron en minutos 7 y 37.
- 2026-11-23 Rediseño azul-violeta; filtro de fechas con 'Año-Mes' y medida Fin del período.
- 2026-11-24 Glosario y "?" de cinco partes en Macro (102) y Energía (52).
- 2026-11-29 D1: el repo de trabajo vive en C:\Users\Usuario\Proyectos\tableros-ar, fuera de OneDrive.
- 2026-11-29 D2: el PBIP de cada tablero en el repo es la fuente de verdad (empezando por Macro).
- 2026-11-29 D3: disparador externo del workflow dentro de GitHub ("Reloj Macro"), sin Google Apps Script
  (Camilo prefirió no sumar Google; el repo es público, así que los minutos de Actions no cuestan).
- 2026-11-30 D4: la tarjeta principal del dólar de convertibilidad muestra los tres escalones juntos
  (sobre brutas, sobre netas sin deuda de corto plazo, sobre netas estrictas).
- 2026-11-29 D7: borrados uno por uno con lista previa (hecho para Macro).
- 2026-12-09 Elecciones AR: alcance A + B (ordenar, publicar y nivel Macro: PBIP en el repo, "?" y Glosario).
- Pendientes de decisión: D5 (mergear el PR #1 de Elecciones), D6 (bajar el .pbix de Energía).
