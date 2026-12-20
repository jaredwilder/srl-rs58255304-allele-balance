#!/bin/sh
# $1 study  $2 run  $3 sample  $4 url
# Keeps a result in res/ only when count3 read >= 15,000,000 reads. A short stream
# (network drop, timeout) is moved to res-short/ so a later pass can re-run the run.
f=/srv/doubt-srl/res/$2.tsv
[ -s "$f" ] && exit 0
mkdir -p /srv/doubt-srl/res-short
curl -s --retry 3 --retry-delay 30 -m 3600 "$4" | gzip -dc 2>/dev/null | head -n 60000000 | nice -n 10 python3 /srv/doubt-srl/count3.py "$1" "$2" "$3"
n=$(awk -F'\t' 'NR==2{print $4}' "$f" 2>/dev/null)
if [ "${n:-0}" -lt 15000000 ] 2>/dev/null; then mv -n "$f" /srv/doubt-srl/res-short/$2.tsv 2>/dev/null; fi
exit 0
