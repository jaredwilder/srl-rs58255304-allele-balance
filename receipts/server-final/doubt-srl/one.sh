#!/bin/sh
[ -s /srv/doubt-srl/res/$2.tsv ] && exit 0
curl -s -m 1800 "$4" | gzip -dc 2>/dev/null | head -n 60000000 | nice -n 10 python3 /srv/doubt-srl/count3.py "$1" "$2" "$3"
