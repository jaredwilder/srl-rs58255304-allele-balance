#!/bin/sh
# $1 study  $2 run  $3 sample  $4 url  $5 expected depth (min of 15M and the ENA read count)
# count3.py writes its result to /srv/doubt-srl/res/<run>.tsv (hard-coded). Read it there, then move it here.
# Keep only the first CAP bytes of the compressed FASTQ (default 1.1 GB, enough for most runs' 15,000,000 reads),
# resuming by byte offset after a dropped connection. Count only what was read; short results are set aside.
out=/srv/doubt-srl-geuv/res/$2.tsv
[ -s "$out" ] && exit 0
mkdir -p /srv/doubt-srl-geuv/dl /srv/doubt-srl-geuv/res-short
dl=/srv/doubt-srl-geuv/dl/$2_1.fastq.gz
cap=${CAP:-1100000000}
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
src=/srv/doubt-srl/res/$2.tsv
if [ -s "$src" ]; then
  n=$(awk -F'\t' 'NR==2{print $4}' "$src")
  if [ "${n:-0}" -lt "$5" ] 2>/dev/null; then d=res-short; else d=res; fi
  mv -n "$src" "/srv/doubt-srl-geuv/$d/$2.tsv"
fi
rm -f "$dl"
exit 0
