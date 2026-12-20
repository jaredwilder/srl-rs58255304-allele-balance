#!/bin/sh
# $1 study  $2 run  $3 sample  $4 url
# Keep only the first 1.1 GB of the compressed FASTQ (enough for 15,000,000 reads), resuming by
# byte offset after a dropped connection. Count only what was read; short results are set aside.
f=/srv/doubt-srl-geuv/res/$2.tsv
[ -s "$f" ] && exit 0
mkdir -p /srv/doubt-srl-geuv/dl /srv/doubt-srl-geuv/res-short
dl=/srv/doubt-srl-geuv/dl/$2_1.fastq.gz
cap=1100000000
i=0
while :; do
  have=$(stat -c %s "$dl" 2>/dev/null || echo 0)
  [ "$have" -ge "$cap" ] && break
  if [ "$have" -eq 0 ]; then
    curl -s -m 3600 -r 0-$((cap-1)) "$4" -o "$dl"
  else
    curl -s -m 3600 -r "$have-$((cap-1))" "$4" >> "$dl"
  fi
  i=$((i+1)); [ $i -ge 25 ] && break
  sleep 10
done
head -c $cap "$dl" | gzip -dc 2>/dev/null | head -n 60000000 | nice -n 10 python3 /srv/doubt-srl/count3.py "$1" "$2" "$3"
n=$(awk -F'\t' 'NR==2{print $4}' "$f" 2>/dev/null)
if [ "${n:-0}" -lt "$5" ] 2>/dev/null; then mv "$f" /srv/doubt-srl-geuv/res-short/$2.$(date +%s).tsv 2>/dev/null; fi
rm -f "$dl"
exit 0
