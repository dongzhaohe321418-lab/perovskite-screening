#!/bin/bash
# la-y-donor: DFT cells, one at a time, 64 ranks (bulk 16), in ORDER_RUN order. Relaunch after an interruption; finished cells are skipped.
# used_s counts the time this queue runs, across relaunches. No cell starts if it could end after CAP_H (15 min allowed per cell, 30 min per bulk relaxation).
W=${W:-/data/work/s9_lay}; RUN=${RUN:-/usr/local/bin/run_qe.sh}; NP=${NP:-64}; CAP_H=${CAP_H:-2}
cd "$W" || exit 1
exec 9> .lock; flock -n 9 || { echo "queue already running"; exit 1; }
log(){ echo "$(date -u +%FT%TZ) $*" >> queue.log; }
( cd inputs && sha256sum -c --quiet SHA256SUMS ) || { log "CHECKSUM FAILED"; exit 2; }
fail=0; log "START used_s=$(cat used_s 2>/dev/null || echo 0)"
while read -r L; do
  [ -z "$L" ] && continue
  case $L in s9_bulk_*) lim=1800; np=${NP_BULK:-16};; *) lim=900; np=$NP;; esac      # bulk cells: 8-atom relaxations, 16 ranks
  o=$L/$L.out; u=$(cat used_s 2>/dev/null || echo 0)
  if grep -qs 'JOB DONE' "$o" && ! grep -q 'convergence NOT achieved' "$o"; then log "SKIP $L"; continue; fi
  if [ -e "$o" ]; then log "HELD $L: earlier output without convergence; needs the one rerun by hand"; continue; fi
  [ $((u + lim)) -gt "$(awk "BEGIN{printf \"%d\", $CAP_H*3600}")" ] && { log "CAP before $L used_s=$u"; break; }
  mkdir -p "$L"; cp "inputs/$L.in" "$L/"; log "BEGIN $L"; t=$SECONDS
  timeout $lim "$RUN" "$W/$L/$L.in" "$np" < /dev/null >> "$L/run.log" 2>&1 9>&-
  echo $((u + SECONDS - t)) > used_s
  if grep -qs 'JOB DONE' "$o" && ! grep -q 'convergence NOT achieved' "$o"; then log "END $L"; fail=0
  else log "FAILED $L"; fail=$((fail+1)); [ $fail -ge 2 ] && { log "two failures in a row; stopped"; break; }; fi
done < inputs/ORDER_RUN
log "QUEUE_END used_s=$(cat used_s 2>/dev/null || echo 0)"; touch QUEUE_DONE
