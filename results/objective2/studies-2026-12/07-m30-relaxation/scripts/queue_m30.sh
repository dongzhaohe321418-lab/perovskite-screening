#!/bin/bash
# One relaxation at a time, 64 ranks, in ORDER_RUN order. Relaunch it after a node interruption; it carries on.
# Budget: used_s counts every minute in which this queue is alive, across relaunches. At CAP_H it stops pw.x cleanly.
# Rules: one restart per cell at most; an nstep end or a BFGS/SCF failure is reported and never rerun.
W=${W:-/data/work/s4_m30}; RUN=${RUN:-/usr/local/bin/run_qe.sh}; NP=${NP:-64}; CAP_H=${CAP_H:-97}; TICK=${TICK:-60}; NMAX=201
cd "$W" || exit 1
exec 9> .lock; flock -n 9 || { echo "queue already running"; exit 1; }
log(){ echo "$(date -u +%FT%TZ) $*" >> queue.log; }
used(){ cat used_s 2>/dev/null || echo 0; }
cap=$(awk "BEGIN{printf \"%d\", $CAP_H*3600}")
over(){ [ "$(used)" -ge "$cap" ]; }
# done test: s4_ labels are single points, all others are relaxations
conv(){ case $(basename "$1") in s4_*) grep -qs '^!' "$1" && grep -q 'JOB DONE' "$1";; *) grep -qs 'bfgs converged' "$1";; esac; }
log "START used_s=$(used) cap_s=$cap"
while read -r L; do
  [ -z "$L" ] && continue
  d=$W/$L; p1=$d/$L.p1; p2=$d/$L.p2
  if conv "$p1.out" || conv "$p2.out"; then log "SKIP $L converged"; continue; fi
  [ -e "$d/FINAL_UNCONVERGED" ] && { log "SKIP $L unconverged"; continue; }
  over && { log "CAP reached before $L"; break; }
  rm -f "${d:?}/${L:?}.EXIT" "${d:?}/tmp/${L:?}.EXIT"
  if [ ! -e "$p1.out" ]; then P=$p1
  elif [ -e "$p2.out" ]; then log "UNCONVERGED $L: second part ended without convergence"; touch "$d/FINAL_UNCONVERGED"; continue
  elif grep -q 'JOB DONE' "$p1.out" && ! grep -qi 'stopped by user' "$p1.out"; then
    log "UNCONVERGED $L: part 1 ended on its own without convergence"; touch "$d/FINAL_UNCONVERGED"; continue
  else
    k=$(grep -c '^!' "$p1.out"); P=$p2
    if [ "$k" -ge 1 ] && [[ $L != s4_* ]]; then
      sed -E "s/^( *calculation .*)$/\1\n   restart_mode     = 'restart'/; s/^( *nstep +=).*/\1 $((NMAX-k))/" "$p1.in" > "$p2.in"
    else [ -e "$d/tmp" ] && mv "$d/tmp" "$d/tmp.part1"; cp "$p1.in" "$p2.in"; fi
    log "RESTART $L after k=$k"
  fi
  log "BEGIN $L $(basename "$P")"
  "$RUN" "$P.in" "$NP" < /dev/null >> "$d/run.log" 2>&1 9>&- &
  J=$!; t=$SECONDS
  while kill -0 $J 2>/dev/null; do
    sleep "$TICK"; n=$SECONDS; echo $(( $(used) + n - t )) > used_s.new && mv used_s.new used_s; t=$n
    if over; then mkdir -p "$d/tmp"; touch "$d/$L.EXIT" "$d/tmp/$L.EXIT"; fi
  done
  wait $J
  if conv "$P.out"; then log "END $L converged used_s=$(used)"
  elif over; then log "CAP reached during $L used_s=$(used)"; break
  elif [ "$P" = "$p2" ] || grep -q 'JOB DONE' "$P.out"; then log "UNCONVERGED $L used_s=$(used)"; touch "$d/FINAL_UNCONVERGED"
  else log "FAILED $L without JOB DONE; queue stops for a look used_s=$(used)"; exit 2; fi
done < ORDER_RUN
log "QUEUE_END used_s=$(used)"; touch QUEUE_DONE
