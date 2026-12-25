#!/bin/bash
# Run on the node from the unpacked bundle: checks every input, then lays out /data/work/s4_m30 (one directory per label).
set -euo pipefail
B=$(cd "$(dirname "$0")/.." && pwd); W=${W:-/data/work/s4_m30}
(cd "$B/inputs" && sha256sum -c --quiet SHA256SUMS); (cd "$B/inputs_fixed_geometry" && sha256sum -c --quiet SHA256SUMS)
[ -e "$W" ] && { echo "refused: $W exists"; exit 1; }
mkdir -p "$W"; cp "$B/scripts/ORDER_RUN" "$B/scripts/queue_m30.sh" "$W/"
while read -r L; do mkdir "$W/$L"
  if [ -e "$B/inputs/$L.p1.in" ]; then cp "$B/inputs/$L.p1.in" "$W/$L/"; else cp "$B/inputs_fixed_geometry/$L.in" "$W/$L/$L.p1.in"; fi
done < "$W/ORDER_RUN"
if [ -d "${PSEUDO:-/data/pseudo}" ]; then awk '/ATOMIC_SPECIES/{f=1;next} /^$/{f=0} f{print $3}' "$W"/*/*.p1.in | sort -u | while read -r u; do [ -s "${PSEUDO:-/data/pseudo}/$u" ] || { echo "missing pseudopotential $u"; exit 1; }; done; fi
echo "staged $(wc -l < "$W/ORDER_RUN") cells in $W"
