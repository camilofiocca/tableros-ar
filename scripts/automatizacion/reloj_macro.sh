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

# Día hábil cuyos turnos le tocan a esta corrida del Reloj: hoy si todavía quedan turnos
# (y no es sábado ni domingo); si no, el próximo día de lunes a viernes. Formato AAAA-MM-DD.
dia_objetivo() {
  local t=$1 d
  d=$(date -d "@$t" +%Y-%m-%d)
  if (( 10#$(date -d "@$t" +%H%M) >= 10#$ULTIMO_TURNO )); then d=$(date -d "$d +1 day" +%Y-%m-%d); fi
  while (( $(date -d "$d" +%u) > 5 )); do d=$(date -d "$d +1 day" +%Y-%m-%d); done
  echo "$d"
}

# Modo CALCULAR_DIA=1: solo decide el día de la corrida (lo usa el primer trabajo del workflow).
if [[ "${CALCULAR_DIA:-0}" == "1" ]]; then
  d=$(dia_objetivo "$inicio")
  echo "Día de esta corrida del Reloj: $d"
  [[ -n "${GITHUB_OUTPUT:-}" ]] && echo "dia=$d" >> "$GITHUB_OUTPUT"
  exit 0
fi

DIA=${DIA:-$(dia_objetivo "$inicio")}
primero=$(date -d "$DIA ${PRIMER_TURNO:0:2}:${PRIMER_TURNO:2:2}" +%s)
ultimo=$(date -d "$DIA ${ULTIMO_TURNO:0:2}:${ULTIMO_TURNO:2:2}" +%s)
fin_tramo=$((inicio + TRAMO_SEG))
echo "Turnos del $DIA (de $PRIMER_TURNO a $ULTIMO_TURNO)"

disparados=0
while true; do
  t=$(proximo_turno)
  (( t < primero )) && t=$primero
  if (( t > ultimo )); then echo "Terminaron los turnos del $DIA."; break; fi
  if (( t > fin_tramo )); then
    # El próximo turno cae después de este tramo (por ejemplo, de noche o en el fin de semana):
    # se espera hasta el final del tramo y sigue el tramo siguiente.
    espera=$((fin_tramo - $(ahora)))
    if (( espera > 0 )); then
      echo "Próximo turno $(date -d "@$t" '+%a %d/%m %H:%M'): lo toma un tramo siguiente (espero ${espera} s)"
      esperar "$espera"
    fi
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

[[ "${SIMULAR:-0}" == "1" ]] && echo "FIN_VIRTUAL=$(ahora)"
exit 0
