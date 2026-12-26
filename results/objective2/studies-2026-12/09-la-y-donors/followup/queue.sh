#!/bin/bash
# la-y-donor follow-up: DFT cells, one at a time, large cells on 64 ranks and 8-atom cells on NP_BULK, in ORDER_RUN order. A failed cell never stops the others. Relaunch after an interruption; finished cells are skipped.
# used_s counts the time this queue runs, across relaunches. No cell starts if it could end after CAP_H (15 min allowed per large cell, 35 min per YI3 relaxation, 6 min per LaI3 single point).
# RUN_BULK: command for the 8-atom cells, called as RUN_BULK <input> <ranks>; a version with k-point pools is faster and gives the same energies.
W=${W:-/data/work/s9b_lay}; RUN=${RUN:-/usr/local/bin/run_qe.sh}; NP=${NP:-64}; CAP_H=${CAP_H:-1.5}; RUN_BULK=${RUN_BULK:-$RUN}
cd "$W" || exit 1
exec 9> .lock; flock -n 9 || { echo "queue already running"; exit 1; }
log(){ echo "$(date -u +%FT%TZ) $*" >> queue.log; }
( cd inputs && sha256sum -c --quiet SHA256SUMS ) || { log "CHECKSUM FAILED"; exit 2; }
log "START used_s=$(cat used_s 2>/dev/null || echo 0)"
while read -r L; do
  [ -z "$L" ] && continue
  case $L in *sp) lim=360; np=${NP_BULK:-16}; run=$RUN_BULK;; s9_bulk_*) lim=2100; np=${NP_BULK:-16}; run=$RUN_BULK;; *) lim=900; np=$NP; run=$RUN;; esac
  o=$L/$L.out; u=$(cat used_s 2>/dev/null || echo 0)
  if grep -qs 'JOB DONE' "$o" && ! grep -q 'convergence NOT achieved' "$o"; then log "SKIP $L"; continue; fi
  if [ -e "$o" ]; then log "HELD $L: earlier output without convergence; needs the one rerun by hand"; continue; fi
  [ $((u + lim)) -gt "$(awk "BEGIN{printf \"%d\", $CAP_H*3600}")" ] && { log "CAP before $L used_s=$u"; continue; }
  mkdir -p "$L"; cp "inputs/$L.in" "$L/"; log "BEGIN $L"; t=$SECONDS
  timeout $lim $run "$W/$L/$L.in" "$np" < /dev/null >> "$L/run.log" 2>&1 9>&-
  echo $((u + SECONDS - t)) > used_s
  if grep -qs 'JOB DONE' "$o" && ! grep -q 'convergence NOT achieved' "$o"; then log "END $L"
  else log "FAILED $L"; fi
done < inputs/ORDER_RUN
log "QUEUE_END used_s=$(cat used_s 2>/dev/null || echo 0)"; touch QUEUE_DONE
