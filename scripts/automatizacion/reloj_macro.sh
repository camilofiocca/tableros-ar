#!/usr/bin/env bash
# Reloj de Macro: dispara el ETL de Macro (workflow actualizar.yml, tablero=macro) a las :07 y :37
# de cada hora, de 08:07 a 20:07 hora Argentina, de lunes a viernes.
#
# Por qué existe: las corridas programadas (cron) de GitHub llegan tarde o se saltean (unas 4 por día
# en vez de 26). Las corridas pedidas con workflow_dispatch, en cambio, arrancan en el momento.
# Este script corre dentro del workflow "Reloj Macro" (.github/workflows/reloj-macro.yml): se queda
# esperando hasta cada turno y dispara el ETL. Antes de llegar al límite de 6 horas por trabajo,
# lanza otra corrida de sí mismo (relevo) y termina.
#
# Variables:
#   DRY_RUN=1   no dispara nada, solo muestra lo que haría (para probar)
#   SIMULAR=1   no espera de verdad: avanza un reloj virtual (para probar un día entero en segundos)
#   AHORA=<epoch>  hora de inicio del reloj virtual (solo con SIMULAR=1)
#   PROBAR=1    dispara el ETL una sola vez ya mismo y termina (verifica permisos de punta a punta)
#   RELEVO_SEG  segundos máximos antes de pasar el relevo (por defecto 19800 = 5 h 30 min)
set -euo pipefail
export TZ=America/Argentina/Buenos_Aires

RELEVO_SEG=${RELEVO_SEG:-19800}
PRIMER_TURNO=0807
ULTIMO_TURNO=2007

if [[ "${SIMULAR:-0}" == "1" ]]; then
  reloj=${AHORA:?con SIMULAR=1 hay que pasar AHORA}
  ahora() { echo "$reloj"; }
  esperar() { reloj=$((reloj + $1)); }
else
  ahora() { date +%s; }
  esperar() { sleep "$1"; }
fi

disparar() {
  if [[ "${DRY_RUN:-0}" == "1" || "${SIMULAR:-0}" == "1" ]]; then
    echo "  (prueba) dispararía: $*"
  else
    gh workflow run "$@"
  fi
}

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

if [[ "${PROBAR:-0}" == "1" ]]; then
  echo "Prueba: disparo el ETL de Macro una vez y termino."
  disparar actualizar.yml -f tablero=macro
  exit 0
fi

inicio=$(ahora)
echo "Reloj Macro: inicio $(date -d "@$inicio" '+%a %Y-%m-%d %H:%M')"

while true; do
  t=$(proximo_turno)
  dia=$(date -d "@$t" +%u)
  hm=$((10#$(date -d "@$t" +%H%M)))
  if (( dia > 5 )); then echo "Fin de semana: no hay turnos."; exit 0; fi
  if (( hm > 10#$ULTIMO_TURNO )); then echo "Terminaron los turnos de hoy."; exit 0; fi
  if (( hm < 10#$PRIMER_TURNO )); then
    t=$(date -d "$(date -d "@$t" +%Y-%m-%d) 08:07" +%s)
  fi
  if (( t - inicio > RELEVO_SEG )); then
    echo "Relevo: lanzo otra corrida del reloj y termino (el próximo turno es $(date -d "@$t" +%H:%M))."
    disparar reloj-macro.yml
    exit 0
  fi
  espera=$((t - $(ahora)))
  (( espera < 0 )) && espera=0
  echo "Próximo turno $(date -d "@$t" '+%H:%M') (espero ${espera} s)"
  esperar "$espera"
  echo "Turno $(date -d "@$(ahora)" '+%H:%M'): disparo el ETL de Macro"
  disparar actualizar.yml -f tablero=macro || echo "::warning::No se pudo disparar el ETL en el turno $(date -d "@$(ahora)" +%H:%M)"
done
