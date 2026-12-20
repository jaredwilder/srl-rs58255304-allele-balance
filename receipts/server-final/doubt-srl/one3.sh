#!/bin/sh
# $1 study  $2 run  $3 sample  $4 url
# Download to disk with resume and retries; count only the complete file.
f=/srv/doubt-srl/res/$2.tsv
[ -s "$f" ] && exit 0
mkdir -p /srv/doubt-srl/dl /srv/doubt-srl/res-short
dl=/srv/doubt-srl/dl/$2_1.fastq.gz
i=0
until curl -s -C - -o "$dl" -m 7200 "$4"; do
  i=$((i+1)); [ $i -ge 12 ] && break; sleep 20
done
gzip -dc "$dl" 2>/dev/null | head -n 60000000 | nice -n 10 python3 /srv/doubt-srl/count3.py "$1" "$2" "$3"
n=$(awk -F'\t' 'NR==2{print $4}' "$f" 2>/dev/null)
if [ "${n:-0}" -lt 15000000 ] 2>/dev/null; then mv "$f" /srv/doubt-srl/res-short/$2.$(date +%s).tsv 2>/dev/null; fi
rm -f "$dl"
exit 0
