# Documentación del Tablero Macro AR

Documentación completa del tablero: cada indicador, cada página, cada gráfico y cómo se construyó.

- Documento: https://docs.google.com/document/d/1DvXD3ywDbrLYq5D66CuIxoI8_MFSLe1BjqymKWDIn9Y/edit
- Carpeta única de Drive de los dos tableros (Macro AR y Energía AR): https://drive.google.com/drive/folders/1UhbLEthqxTQK40QCZrO1fIqJNuWRzMV-
- Subcarpeta Macro AR (documento, scripts, modelo y medidas): https://drive.google.com/drive/folders/1N162eY2ohutksyt7h38ZllfohoE5Ina1
- Subcarpeta Energía AR: https://drive.google.com/drive/folders/1T0DfaLjMJgTn0NtxW7Qt2gbf-emBTO1_
- Planilla de datos: https://docs.google.com/spreadsheets/d/1JkyIFA9AQt4_txuVIHwI9zfNR99iUHNzsujTBAlT_m8
- Notebook de referencia: [notebooks/Tablero Macro AR - ETL v3.ipynb](../notebooks/Tablero%20Macro%20AR%20-%20ETL%20v3.ipynb)

El repo es la versión de referencia de los notebooks y del workflow. La carpeta de Drive guarda el proyecto de Power BI, las medidas DAX y los scripts de construcción.

## Filtro de fechas (23/11/2026)

Las tablas mensuales (`series` en Macro; `series`, `empresas` y `cuencas` en Energía) tienen una columna oculta `'Año-Mes'` y se relacionan con `Calendario['Año-Mes']` de muchos a muchos, con filtro en un solo sentido. En Energía, la potencia instalada se relaciona por año. Las tarjetas de "último dato" muestran el último dato hasta el fin de la ventana elegida, con la medida:

```dax
Fin del período = CALCULATE ( MAX ( Calendario[Fecha] ), REMOVEFILTERS ( Rangos[Rango] ) )
```

No usar `REMOVEFILTERS ( Rangos )` entera: también tira el filtro de fechas del segmentador. Los scripts que generan el `Medidas.tmdl` nuevo están en `scripts/powerbi/`. Límites: el segmentador "desde/hasta" y los botones de período se intersectan (usar uno u otro), y el semáforo y los textos del Resumen muestran siempre el último dato publicado.

**Arreglo del 30/11/2026:** los segmentadores "desde/hasta" (grupo de sincronización "Fecha") habían quedado guardados con un
rango fijo (04/06/2024–11/11/2026), y el tablero publicado no mostraba nada posterior al 11/11. Ahora no tienen rango guardado
(van del 01/01/2017 al 31/12 del año en curso) y la ventana por defecto la da el botón de período **"3 años"** (grupo "Rango"),
que se mueve solo porque `Rangos` se recalcula con TODAY() en cada refresco. Al guardar en Desktop, no tocar el segmentador
de fechas; si en el diff aparece `startDate`/`endDate` o un `filter` con fechas en un `*_periodo/visual.json`, quitarlo antes
del commit. En Power BI web, si alguien ve fechas viejas: "Restablecer valores predeterminados".

## Página Deuda (24/11/2026)

Deuda pública bruta de la Administración Central, externa e interna, con y sin intereses. Fuente: Boletín Mensual de la Secretaría de Finanzas (cuadros A.2, A.3 y A.5), en millones de dólares; la deuda en pesos se convierte al tipo de cambio de cada fecha.

- **ETL:** `scripts/etl/deuda_etl.py`, ejecutado por el notebook de Macro (celdas del paso de deuda). Escribe dos pestañas en la planilla de datos: `deuda` (fecha, id, valor) y `deuda_series` (id, grupo, serie, orden).
- **Modelo:** tablas `deuda` y `deuda_series`, relacionadas por `id`; `deuda['Año-Mes']` (oculta) se relaciona con `Calendario['Año-Mes']` igual que el resto de las series, así que el filtro de fechas funciona igual. 36 medidas nuevas en las carpetas "Deuda" y "Etiquetas" de `Medidas`.
- **Interpretación:** externa = legislación extranjera, interna = legislación argentina (no depende de quién tiene el bono). "Con intereses" = tasa fija o variable; "sin intereses" = tasa cero (LECAP, letras y bonos CER sin cupón), que no paga cupón pero rinde por descuento o inflación. Los intereses pagados son solo los intereses en efectivo: en cupón cero todo el pago figura como capital.
- **Control:** a octubre de 2026 el total es USD 489,6 mil M (externa 162,9; interna 326,7; con intereses 348,4; sin intereses 138,7).
- **Página (publicada y guardada el 24/11/2026, antes de "Mapa"):** 8 tarjetas (deuda total, % externa, % interna, % con intereses, % sin intereses, intereses pagados en 12 meses, % en moneda extranjera y variación interanual), 4 gráficos (interna vs. externa; por moneda y tasa; por instrumento; intereses pagados por mes), un cuadro de lectura automática (`Lectura de la deuda`) y las notas "Cómo leer esta página". Los botones de período (3 m / 1 año / 3 años / Todo) cambian los gráficos; las tarjetas muestran el último dato de la ventana elegida.
- **Pendiente:** el PBIP local no es idéntico a la versión publicada (los respaldos están en `_respaldo\antes de Deuda 2026-11-24` en la carpeta local del tablero); Power BI Desktop muestra "Aplicar cambios externos" y conviene no aplicarlo hasta decidir cuál es la versión buena. Falta sumar el Boletín Mensual al texto de "Datos y fuentes".

## Página Actividad con todos los sectores del EMAE (24/11/2026)

La página Actividad muestra ahora los 16 sectores del EMAE (INDEC) y no solo industria, construcción y agro.

- **ETL:** el notebook de Macro suma 13 series sectoriales (`emae_pesca`, `emae_minas`, `emae_electricidad`, `emae_comercio`, `emae_hoteles`, `emae_transporte`, `emae_financiero`, `emae_inmobiliario`, `emae_admin_publica`, `emae_ensenianza`, `emae_salud`, `emae_serv_comunitarios`, `emae_impuestos`) con sus rezagos tolerados (commit 1c25fa8). Se verificó que la hoja `kpis` de la planilla trae los 16 sectores (último dato: 2026-08-01).
- **Modelo:** medida `'Var. interanual sectores' = AVERAGE ( kpis[var_interanual] )` en la carpeta "Actividad" de `Medidas`; columnas calculadas `indicadores['Grupo actividad']` ("Sector EMAE" u "Otro") e `indicadores['Sector EMAE corto']` (nombre sin el prefijo "EMAE "). Las columnas calculadas necesitan un refresco del modelo antes de poder usarse en un visual.
- **Visual principal:** barras horizontales "¿Qué sectores crecen y cuáles caen?" con la variación interanual de cada sector, filtro de nivel de objeto visual `Grupo actividad = Sector EMAE`, etiquetas de datos, letra 10 y nombres completos (sin puntos suspensivos). Reemplaza al gráfico de 3 líneas (industria, construcción, agro), que se eliminó.
- **Distribución:** a la izquierda el gráfico de sectores; a la derecha una grilla de 2 × 2 (EMAE desestacionalizado, EMAE interanual, mercado laboral EPH y salario real), cada uno de 340 × 244 px.

## Glosario y ayuda "?" en todos los tableros (24/11/2026)

**Glosario (Macro AR):** página **Glosario** (la última, después de "Datos") con 63 términos agrupados en 7 bloques (conceptos generales, precios, actividad y empleo, dólar y reservas, tasas y dinero, externo y fiscal, deuda pública): qué significa cada indicador, sigla o concepto del tablero. Vive en una tabla calculada `Glosario` del modelo (`DATATABLE` con las columnas término, grupo y definición); no está en la planilla de datos, así que **solo existe en el modelo de Power BI**. Al escribirla en la vista TMDL de Power BI web, la tabla calculada tiene que llevar `source = ```` con las tres comillas invertidas en la **misma línea** que `source =`; si el bloque empieza en la línea siguiente, el modelo no valida. Respaldo del contenido: [`docs/glosario_macro.tmdl`](glosario_macro.tmdl) (script `createOrReplace` listo para pegar en la vista TMDL: Abrir modelo semántico → Vista TMDL → pegar → Aplicar). Para sacar una copia nueva: clic derecho en la tabla `Glosario` del panel Datos → Script de TMDL a → Pestaña Script. Si se agrega o cambia un término, actualizar el modelo y también este archivo.

**Ayuda "?" en cada tarjeta, gráfico y tabla:** al pasar el mouse por el "?" del encabezado aparece un texto en cinco partes: *Qué es* (define el concepto con la sigla desplegada: por ejemplo, qué es el EMAE o qué es la potencia instalada), *Qué muestra esta tarjeta / este gráfico / esta tabla* (qué intenta mostrar el visual), *Cómo leerlo*, *Comparación* (contra qué se compara el dato) y *Fuente*. Cobertura:

| Tablero | Páginas con "?" |
|---|---|
| Macro AR | las 12 páginas de contenido (Resumen, Pulso, Precios, Actividad, Dólar, Convertibilidad, Monetario, Externo y fiscal, Deuda, Mapa, Explorador, Datos) |
| Energía AR | las 7 (Resumen 10, Matriz eléctrica 8, Petróleo y gas 9, Empresas 5, Electricidad 7, Gas natural 8, Comercio exterior 5: 52 objetos) |

No llevan "?" los segmentadores, el navegador de páginas, los cuadros de texto, la tarjeta "Actualizado", la lectura de la deuda (visual "Tarjeta" nuevo, sin encabezado) ni los dos objetos de la página Glosario.

**Verificación (24/11/2026):** *Macro:* se descargó el `.pbix` y se revisó por dentro. En ese formato (PBIR) cada visual es `Report/definition/pages/<página>/visuals/<visual>/visual.json` y el texto de la ayuda está en `visual.visualContainerObjects.visualHeaderTooltip[0].properties.text`. La copia final tiene **102 visuales con ayuda y los 102 empiezan con "Qué es:"**, con las cinco partes y sin textos repetidos (un texto repetido delata que se corrió al visual vecino). La copia con los textos completos está en [`docs/ayuda_macro.json`](ayuda_macro.json) (página, visual, tipo y texto). Quedan sin ayuda solo los excluidos de arriba y la página oculta de tooltip. *Energía:* los 52 textos se escribieron y se verificaron uno por uno en la web (se vuelve a seleccionar cada visual y se compara el contenido del cuadro con el texto esperado: 52 de 52 OK, y Power BI confirmó "Informe guardado"). **El `.pbix` local de Energía todavía no se bajó**, así que esos textos solo existen en la web; al bajarlo, repetir la auditoría y guardar `docs/ayuda_energia.json` con el mismo script que Macro.

**Causa de los textos perdidos:** escribir en el cuadro "Texto de información" y no confirmar. Lo que funcionó: después de escribir, presionar **Tab** (o hacer clic en una zona neutra del panel, como la etiqueta "Formato visual") y recién ahí Ctrl+S; hacer clic en los encabezados del panel (por ejemplo "Visualizaciones" o la sección "Íconos de encabezado") contrae la sección o el panel y puede perder el texto. Después de guardar hay que comprobarlo en vista de lectura o, mejor, en el `.pbix` descargado.

**Convención de los textos:** cinco líneas, `Qué es: … / Qué muestra esta tarjeta (o este gráfico, esta tabla, este panel): … / Cómo leerlo: … / Comparación: … / Fuente: …`. La primera línea define el concepto en palabras simples y con la sigla desplegada (por ejemplo, "el EMAE (Estimador Mensual de Actividad Económica) es el índice con el que el INDEC mide mes a mes cuánto produce la economía…"); la segunda dice qué intenta mostrar ese visual. Las definiciones que se repiten (EMAE, IPC, núcleo, REM, TAMAR, carry trade, base monetaria, dólar de convertibilidad, banda, reservas, balanza comercial, resultado primario; en Energía: petróleo, gas natural, demanda eléctrica, potencia instalada, pico de demanda, balance de gas) se usaron con la misma redacción en todos los visuales que las mencionan. No se escriben valores que se desactualicen (los números cambian con cada corrida del ETL). Si cambia la definición de un indicador, hay que actualizar también su texto de ayuda y la entrada del Glosario. Las líneas se separan con salto de línea real: en Power BI web se ven en renglones distintos.

**Cómo se configura (a mano, en Power BI web):** seleccionar el visual → Formato → General → buscar "Información sobre" → activar **Íconos de encabezado** (si está apagado) → dentro de **Íconos**, activar **Información sobre herramientas** → en la sección "Información sobre herramientas" de esos íconos, cuadro **Texto de información en…** (triple clic dentro y escribir) → clic en otra parte del panel para confirmar → Ctrl+S. No confundir con la sección "Información sobre herramientas" de General de arriba (tooltip al pasar sobre los datos) ni con el campo "Información so…" de la sección Acción de las imágenes. El texto se guarda con el informe y se ve en la vista de lectura.

**Trucos para hacerlo por automatización del navegador** (ventana de 1424 × 613, zoom 61 % en el editor):
- El panel Selección (Vista → Panel de selección) lista los visuales de arriba hacia abajo en la pila (no en el orden de la página), a 24 px de separación desde y ≈ 206; sirve para elegir cada visual sin errores.
- Gráficos y tablas (íconos de encabezado ya activos): clic en el visual del panel Selección → pestaña Formato → General → buscar "Información sobre" → activar el interruptor de **Información sobre herramientas** de la sección Íconos → colapsar Íconos → expandir la sección del texto → desplazar 2 pasos → triple clic en el cuadro y escribir.
- Tarjetas: igual, pero primero hay que activar **Íconos de encabezado** y expandir **Íconos**.
- Imágenes (por ejemplo el mapa): usan el panel "Formato de imagen", con otros controles; no tocar el campo de la sección Acción.
- Si el texto escrito no se confirma, volver a escribirlo: poner el foco con JavaScript sobre el `textarea` (`t.scrollIntoView(); t.focus(); t.select()`), escribir y soltar el foco (`t.blur()`); después Ctrl+S. Verificar siempre en vista de lectura que el tooltip no salga vacío.
- Si el visual ya tiene el ícono activado, el panel se ve distinto (el interruptor ya está en "Activado"): mirar antes de hacer clic para no apagarlo.

**Método por JavaScript que funcionó para los 154 textos (Macro 102 + Energía 52, 24/11/2026):** reemplaza a los pasos de clic de arriba, que fallaban cada tanto.
- Elegir cada visual por su **posición en la página** (los contenedores `div.visualContainer` del DOM; la posición se pasa a las coordenadas del `.pbix` dividiendo por el ancho/1280), no por coordenadas de pantalla: el editor cambia de tamaño y de zoom.
- Seleccionar con eventos `pointerdown/mousedown/pointerup/mouseup/click` en la esquina del contenedor (en tablas e imágenes, sobre el contenedor mismo).
- Abrir el panel: botón "Formato visual" → pestaña General → buscador con "Información sobre". Si la sección "Información sobre herramientas de ayuda" aparece colapsada (`aria-expanded="false"`), expandirla; si no, el cuadro de texto no existe.
- **Guardia por hash:** antes de escribir, comparar el contenido actual del cuadro con el texto viejo esperado (o con alguno de los nuevos); si no coincide, no escribir. Así nunca se pisa el texto de otro visual.
- Escribir con el *setter* nativo de `HTMLTextAreaElement.prototype.value`, disparar `input` y `change`, y soltar el foco (`blur`). **Esperar 2,2 s** antes de seleccionar otro visual: la confirmación es asíncrona y, si se cambia de visual antes, el texto aparece en el visual siguiente.
- Máximo 5–6 visuales por llamada de JavaScript (la llamada se corta a los 45 s). Después de cada página, volver a seleccionar cada visual y comparar el hash (verificación), hacer clic en un área en blanco y guardar con el botón "Guarda este informe." (aparece "Informe guardado").
- Evitar los clics ciegos en el panel "Compilar visual": cambian el tipo de gráfico (pasó una vez; se deshizo con Ctrl+Z).
- Si el navegador deja de devolver capturas de pantalla (error de tiempo de espera), el trabajo por JavaScript sigue funcionando; la confirmación se lee del DOM.
- El informe se abre en la última página en la que se guardó: antes de terminar, guardar parado en **Resumen** para que abra ahí.

## Dólar de convertibilidad en tres escalones (decisión D4, 30/11/2026)

- La tarjeta principal de la página **Dólar** (`dol_k4`, medida `Convertibilidad tres escalones`) muestra los tres escalones juntos en una línea, al último dato:
  **Brutas** = base monetaria / reservas brutas; **Netas** = base / (brutas − encajes en dólares − swap con China), sin restar
  la deuda de corto plazo; **Estrictas** = base / (netas − repos, BOPREAL y organismos de corto plazo). Medidas
  `Escalón 1 sobre brutas`, `Escalón 2 netas sin deuda corta` y `Escalón 3 netas estrictas`; título `Etiqueta Convertibilidad escalones`.
- Constantes (iguales en notebook y DAX): swap 18.000, deuda de corto plazo 6.000, piso de netas 5.000 (por debajo, el escalón queda vacío).
- La serie diaria `dolar_convertibilidad` de la planilla sigue siendo la estricta: es la que grafican "Dólar oficial, de mercado
  y de convertibilidad" y "Dólar a pesos de hoy" (en la leyenda: "Convertibilidad (estrictas)").
- "Lectura del dólar", el recuadro "¿Qué es el dólar de convertibilidad?", el Glosario y el texto automático del notebook
  (hoja `resumen`, fila Cambiario y monetario) dicen los tres valores y cuáles supera el oficial mayorista.

## Mapa, comercio y compras del BCRA (30/11/2026, PR #6)

- **Mapa** (página de 1096 px de alto, ajustada al ancho):
  - Filtro **"Provincias a comparar"** (`map_prov`, varias a la vez; también Ctrl + clic en el ranking). Las elegidas se resaltan en el mapa con borde amarillo.
  - Abajo, **"Evolución"** (`map_evol`, medida `Evolución provincia`): una línea por provincia del indicador elegido. Sin selección muestra las 5 de mayor valor; para eso usa `ALLSELECTED ( provincias )` y `TOPN`.
  - **"Todos los indicadores por provincia"** (`map_comp`): medidas `Prov: …`, una por indicador, con `REMOVEFILTERS ( prov_indicadores )` para no depender del indicador elegido.
- **Externo y fiscal:** "Exportaciones e importaciones" pasó a gráfico de líneas.
- **Monetario:**
  - Tarjeta `cam_k5` (`Compras BCRA en el año (USD M)`, lo comprado desde el 1/1 hasta el último dato).
  - Gráfico `cam_compras` (`Compras BCRA acumuladas en el año`, que arranca de cero cada 1/1), con `Meta de compras del año (USD M)` = 10.000 y `Proyección alta de compras (USD M)` = 17.000, solo para 2026.
  - Fuente de la meta: piso de compras de la fase 4 del programa monetario, que es la meta con el FMI. La proyección alta es la oficial. Si cambian, actualizar las dos medidas y los "?".

## Automatización confiable de Macro (29/11/2026)

- **Problema:** las corridas programadas (cron) de GitHub llegaban tarde o se salteaban: unas 4 por día hábil en vez de 26.
- **Reloj Macro** (`.github/workflows/reloj-macro.yml` + `scripts/automatizacion/reloj_macro.sh`): arranca a las 07:52
  (con respaldo 08:52 y 09:52) y dispara el ETL de Macro con `workflow_dispatch` a las :07 y :37, de 08:07 a 20:07 ART,
  días hábiles (25 turnos). Cubre el día con tres tramos encadenados de hasta 5 h 15 min (un trabajo de GitHub dura
  como máximo 6 h). Las corridas por `workflow_dispatch` arrancan en el momento. El repo es público: sin costo de minutos.
- **Avisos:** al final de cada tramo el Reloj revisa los ETL que disparó; si alguno falló, el Reloj queda en rojo y GitHub
  manda el mail (GitHub → Settings → Notifications → Actions: Email, solo fallidas). Hace falta porque las corridas
  disparadas por el Reloj figuran a nombre de github-actions[bot] y no avisan solas.
- **Control de calidad del ETL de Macro** (última celda del notebook): falla si hay más de 3 series con error, si
  `tc_mayorista`, `reservas`, `base_monetaria`, `dolar_mep` o `riesgo_pais` tienen más de 7 días sin dato, o si faltan
  `ipc_general` o `emae_desest`. Las planillas igual quedan escritas con lo que sí se bajó.
- **Concurrencia:** un grupo por tablero (`tableros-macro`, `tableros-energia`, `tableros-ambos`) sin cortar corridas en
  curso; así una corrida de Macro en espera no reemplaza a una de Energía. El Reloj tiene su propio grupo.
- **Probar:** Actions → "Reloj Macro" → Run workflow con "probar" tildado (dispara el ETL una vez y espera el resultado).
  Simular un día sin disparar nada: `SIMULAR=1 AHORA=$(date -d '2026-11-30 07:52' +%s) bash scripts/automatizacion/reloj_macro.sh`.
- Los cron originales de `actualizar.yml` siguen como respaldo. Después de una semana con el Reloj andando, decidir si se
  quitan los de Macro (con la OK de Camilo).
- **Ojo:** GitHub desactiva los workflows programados de repos públicos tras 60 días sin actividad en el repo. Si eso
  pasa, GitHub avisa por mail: reactivarlos en Actions.

## Archivos y sincronización (desde 29/11/2026: PBIP en el repo)

**Fuente de verdad del informe y del modelo de Macro:** el proyecto PBIP de `powerbi/macro/` en este repo
(informe en PBIR, modelo en TMDL). Copia de trabajo local: `C:\Users\Usuario\Proyectos\tableros-ar`
(fuera de OneDrive). Energía y Elecciones todavía siguen con la regla anterior (abajo) hasta que se pasen a PBIP.

- **Para cambiar algo:** traer lo último (pull) → editar el PBIP (en Power BI Desktop o con Claude) → abrir
  `powerbi/macro/Tablero Macro AR.pbip` en Desktop y revisar → commit → publicar desde Desktop
  (Publicar → Mi área de trabajo → Reemplazar), con la OK de Camilo.
- **Si se editó en Power BI web:** bajar el `.pbix` (Archivo → Descargar este archivo → copia con datos) → abrirlo en
  Desktop → Guardar como → "Archivos de proyecto Power BI (*.pbip)" **encima** de `powerbi/macro/Tablero Macro AR.pbip`
  → revisar el diff → `python scripts/powerbi/auditar_ayuda.py powerbi/macro docs/ayuda_macro.json` → commit
  "Trae cambios hechos en Power BI web: …".
- **Nunca** publicar desde un PBIP sin antes hacer pull, ni desde un archivo viejo.
- El `.pbix` de `Tableros Argentina\01 Macro AR` (OneDrive) queda solo como **respaldo de lo publicado**; se reemplaza
  cuando se publica algo nuevo (el anterior va a `_respaldo`). Estado al 29/11/2026: copia bajada de la web ese día
  (sin cambios de definición respecto del 24/11; solo datos más nuevos), abre en Resumen.
- Git ignora `*.pbix`, `**/.pbi/localSettings.json` y `**/.pbi/cache.abf` (ver `.gitignore`).

**Auditoría de los "?"** (`scripts/powerbi/auditar_ayuda.py`): recorre los `visual.json` del PBIP y controla que cada
texto de ayuda empiece con "Qué es:", tenga las cinco partes (Qué es, Qué muestra, Cómo leerlo, Comparación, Fuente),
no esté repetido y coincida con `docs/ayuda_macro.json`. Sale con código 1 si hay problemas. Con `--exportar` regenera
el JSON de referencia cuando un cambio de texto es intencional. Resultado del 29/11/2026: 102/102 OK.

### Regla anterior (24/11/2026), vigente para Energía y Elecciones


Carpeta única en la computadora de Camilo: `Documentos\BI INTELLIGENCE\POWER BI\Tableros Argentina` (01 Macro AR, 02 Energia AR, 03 Automatizacion GitHub y `LEEME.md`). Los `.pbix` son copias completas (informe y datos) de la versión publicada. La versión principal es la de Power BI web; web y Desktop no se sincronizan solos:

- Si se edita en la web: descargar de nuevo el `.pbix` (Archivo → Descargar este archivo → copia con datos) y reemplazar el de la carpeta.
- Si se edita en Desktop: abrir el `.pbix` de esa carpeta y publicar desde ahí.
- No publicar nunca un archivo viejo. Las carpetas `Documentos\Tablero Macro Argentina` y `Documentos\Tablero Energia Argentina` son versiones viejas.
- **Estado al 24/11/2026:** el `.pbix` de `01 Macro AR` es la copia descargada de la web con los 102 "?" nuevos y abre en Resumen (1.015.199 bytes); las copias anteriores quedaron en `01 Macro AR\_respaldo` (antes del Glosario y antes de los "Qué es"). El `.pbix` de `02 Energia AR` sigue siendo la copia anterior a los "?" de Energía: falta volver a bajarlo (pendiente de la OK de Camilo para descargar). La carpeta Downloads de Camilo tiene copias sueltas de Macro (`Tablero Macro AR (1)` a `(4).pbix` y `Tablero Macro AR.pbix`) que se pueden borrar a mano: la única válida es la de `Tableros Argentina`.

## Tablero Elecciones AR (24/11/2026)

Tercer tablero: presidenciales 1983-2023 (con balotajes y PASO) y diputados nacionales 1983-2025, con foco en las intermedias, por provincia y con mapas interactivos. Toda la documentación está en [docs/elecciones.md](elecciones.md).

- Planilla: https://docs.google.com/spreadsheets/d/1gD1noYKGiWRA_XywAkbpqzelKTGvAwEzuoikLlu1KE8
- Carpeta de Drive: https://drive.google.com/drive/folders/1H-LQNWTWrgwUOOo2qOGjrV_4bb2jS7WN
- Notebook: [notebooks/Tablero Elecciones AR - ETL v1.ipynb](../notebooks/Tablero%20Elecciones%20AR%20-%20ETL%20v1.ipynb)
