while pgrep -x xargs > /dev/null; do sleep 120; done
awk -F"\t" '{print $1, $2, $3, $4}' /srv/doubt-srl/redo.tsv | xargs -P 2 -L 1 /srv/doubt-srl/one.sh
