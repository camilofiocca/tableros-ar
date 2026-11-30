#!/usr/bin/env bash
# Reloj de Macro: dispara el ETL de Macro (workflow actualizar.yml, tablero=macro) a las :07 y :37
# de cada hora, de 08:07 a 20:07 hora Argentina, de lunes a viernes.
#
# Por qué existe: las corridas programadas (cron) de GitHub llegan tarde o se saltean (unas 4 por día
# en vez de 26). Las corridas pedidas con workflow_dispatch, en cambio, arrancan en el momento.
#
# Cómo se usa: lo corre el workflow "Reloj Macro" (.github/workflows/reloj-macro.yml) en tres tramos
# encadenados dentro de una misma corrida (un trabajo de GitHub dura como máximo 6 horas). Cada tramo
# dispara los turnos que le tocan durante TRAMO_SEG segundos y termina. Al final revisa cómo terminaron
# los ETL que disparó: si alguno falló, sale con error para que la corrida del Reloj quede en rojo y
# GitHub mande el mail (las corridas disparadas por el Reloj figuran a nombre de github-actions[bot]
# y no avisan solas).
#
# Variables:
#   PROBAR=1     dispara el ETL una sola vez ya mismo, espera el resultado y termina
#   DRY_RUN=1    no dispara nada, solo muestra lo que haría
#   SIMULAR=1    no espera de verdad: avanza un reloj virtual (para probar un día entero en segundos)
#   AHORA=<epoch>  hora de inicio del reloj virtual (solo con SIMULAR=1)
#   TRAMO_SEG    duración máxima de un tramo, en segundos (por defecto 18900 = 5 h 15 min)
set -euo pipefail
export TZ=America/Argentina/Buenos_Aires

TRAMO_SEG=${TRAMO_SEG:-18900}
PRIMER_TURNO=0807
ULTIMO_TURNO=2007
ESPERA_RESULTADO_SEG=900          # al final del tramo, hasta 15 min para que termine el último ETL

if [[ "${SIMULAR:-0}" == "1" ]]; then
  reloj=${AHORA:?con SIMULAR=1 hay que pasar AHORA}
  ahora() { echo "$reloj"; }
  esperar() { reloj=$((reloj + $1)); }
else
  ahora() { date +%s; }
  esperar() { sleep "$1"; }
fi
prueba() { [[ "${DRY_RUN:-0}" == "1" || "${SIMULAR:-0}" == "1" ]]; }

disparar_etl() {
  if prueba; then echo "  (prueba) dispararía actualizar.yml tablero=macro"; return 0; fi
  gh workflow run actualizar.yml -f tablero=macro
}

# Revisa los ETL disparados por workflow_dispatch desde $1 (epoch). Espera a que terminen
# (hasta ESPERA_RESULTADO_SEG) y devuelve 1 si alguno falló.
revisar_resultados() {
  if prueba; then echo "  (prueba) revisaría los resultados"; return 0; fi
  local desde_iso limite pendientes fallidas
  desde_iso=$(date -u -d "@$1" +%Y-%m-%dT%H:%M:%SZ)
  limite=$(( $(date +%s) + ESPERA_RESULTADO_SEG ))
  while true; do
    read -r pendientes fallidas < <(gh api \
      "repos/$GH_REPO/actions/workflows/actualizar.yml/runs?event=workflow_dispatch&created=>=$desde_iso&per_page=100" \
      --jq '[ ([.workflow_runs[] | select(.status != "completed")] | length),
              ([.workflow_runs[] | select(.conclusion == "failure" or .conclusion == "timed_out")] | length) ] | @tsv')
    if (( pendientes == 0 )) || (( $(date +%s) >= limite )); then break; fi
    sleep 30
  done
  echo "Resultado del tramo: $fallidas ETL fallidos, $pendientes sin terminar."
  if (( fallidas > 0 )); then
    echo "::error::Fallaron $fallidas corridas del ETL de Macro en este tramo. Ver Actions → Actualizar tableros."
    return 1
  fi
  return 0
}

inicio=$(ahora)
echo "Reloj Macro: inicio del tramo $(date -d "@$inicio" '+%a %Y-%m-%d %H:%M')"

if [[ "${PROBAR:-0}" == "1" ]]; then
  echo "Prueba: disparo el ETL de Macro una vez y espero el resultado."
  disparar_etl
  sleep 20
  revisar_resultados "$inicio"
  exit $?
fi

# Próximo turno (:07 o :37) posterior a "ahora" con al menos 30 s de margen.
proximo_turno() {
  local t0 hora0 off t
  t0=$(ahora)
  hora0=$(date -d "$(date -d "@$t0" '+%Y-%m-%d %H'):00" +%s)
  for off in 420 2220 4020; do
    t=$((hora0 + off))
    if (( t > t0 + 30 )); then echo "$t"; return; fi
  done
}

disparados=0
while true; do
  t=$(proximo_turno)
  dia=$(date -d "@$t" +%u)
  hm=$((10#$(date -d "@$t" +%H%M)))
  if (( dia > 5 )); then echo "Fin de semana: no hay turnos."; break; fi
  if (( hm > 10#$ULTIMO_TURNO )); then echo "Terminaron los turnos de hoy."; break; fi
  if (( hm < 10#$PRIMER_TURNO )); then
    t=$(date -d "$(date -d "@$t" +%Y-%m-%d) 08:07" +%s)
  fi
  if (( t - inicio > TRAMO_SEG )); then
    echo "Fin del tramo: el próximo turno ($(date -d "@$t" +%H:%M)) lo toma el tramo siguiente."
    break
  fi
  espera=$((t - $(ahora)))
  (( espera < 0 )) && espera=0
  echo "Próximo turno $(date -d "@$t" '+%H:%M') (espero ${espera} s)"
  esperar "$espera"
  echo "Turno $(date -d "@$(ahora)" '+%H:%M'): disparo el ETL de Macro"
  if disparar_etl; then
    disparados=$((disparados + 1))
  else
    echo "::warning::No se pudo disparar el ETL en el turno $(date -d "@$(ahora)" +%H:%M)"
  fi
done

if (( disparados > 0 )); then
  prueba || sleep 20
  revisar_resultados "$inicio"
fi
