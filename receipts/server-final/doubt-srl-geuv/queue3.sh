#!/bin/sh
# Re-read the GEUVADIS runs that stopped short at the 1.1 GB byte cap, with a 1.5 GB cap.
# Waits for the queue that is still running (pid 44623 = the lost-lines queue) before starting.
while kill -0 44623 2>/dev/null; do sleep 60; done
cd /srv/doubt-srl-geuv || exit 1
ls res-short-cap1100/*.tsv 2>/dev/null | sed 's#.*/##; s/\.tsv$//' > short-runs.txt
awk 'NR==FNR{w[$1]=1;next} ($2 in w)' short-runs.txt geuv.list > short_full.list
echo "short runs to re-read: $(wc -l < short_full.list)"
CAP=1500000000 xargs -P 4 -L 1 /srv/doubt-srl-geuv/one.sh < short_full.list
sh /srv/doubt-srl-geuv/sweep.sh
echo DONE
