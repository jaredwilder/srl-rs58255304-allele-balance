#!/bin/sh
# Move GEUVADIS results that count3.py wrote into the SRP res folder (never overwrites, never deletes).
# Only runs named in geuv.list are touched; SRP files are never in that list.
cd /srv/doubt-srl-geuv || exit 1
moved=0; short=0; missing=0
while read study run sample url depth; do
  src=/srv/doubt-srl/res/$run.tsv
  [ -s "$src" ] || { missing=$((missing+1)); continue; }
  n=$(awk -F'\t' 'NR==2{print $4}' "$src")
  if [ "${n:-0}" -lt "${depth:-0}" ] 2>/dev/null; then d=res-short; short=$((short+1)); else d=res; moved=$((moved+1)); fi
  mv -n "$src" "/srv/doubt-srl-geuv/$d/$run.tsv"
done < /srv/doubt-srl-geuv/geuv.list
echo "moved_to_res=$moved moved_to_res_short=$short"
echo "srp_res_geuv_left=$(cut -d' ' -f2 /srv/doubt-srl-geuv/geuv.list | sort -u | while read r; do [ -e /srv/doubt-srl/res/$r.tsv ] && echo $r; done | wc -l)"
