#!/bin/sh
# Re-run every run in runs.tsv that lacks a full-depth result. Short results are MOVED to
# res-short/ under a unique name (never overwritten, never deleted).
cd /srv/doubt-srl
mkdir -p res-short
awk -F'\t' '{print $1" "$2" "$3" "$4}' runs.tsv | while read s r sm u; do
  f=res/$r.tsv
  if [ -s "$f" ]; then
    n=$(awk -F'\t' 'NR==2{print $4}' "$f")
    [ "${n:-0}" -ge 15000000 ] && continue
    mv "$f" res-short/$r.$(date +%s).tsv
  fi
  echo "$s $r $sm $u"
done > redo5.list
echo "queued $(wc -l < redo5.list) runs"
xargs -P 2 -L 1 /srv/doubt-srl/one4.sh < redo5.list
echo DONE
