#!/bin/sh
# Waits for the running redo to finish, then re-runs every run in runs.tsv that lacks a
# full-depth (>= 15,000,000 reads) result. Short results are MOVED to res-short/, never deleted.
while pgrep -x xargs > /dev/null; do sleep 120; done
cd /srv/doubt-srl
mkdir -p res-short
awk -F'\t' '{print $1" "$2" "$3" "$4}' runs.tsv | while read s r sm u; do
  f=res/$r.tsv
  if [ -s "$f" ]; then
    n=$(awk -F'\t' 'NR==2{print $4}' "$f")
    [ "${n:-0}" -ge 15000000 ] && continue
    mv -n "$f" res-short/$r.tsv
  fi
  echo "$s $r $sm $u"
done > redo3.list
echo "queued $(wc -l < redo3.list) runs"
xargs -P 2 -L 1 /srv/doubt-srl/one2.sh < redo3.list
echo DONE
