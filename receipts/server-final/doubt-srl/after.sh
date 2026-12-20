while [ $(ls /srv/doubt-srl/res | wc -l) -lt 190 ]; do sleep 120; done
awk -F"\t" "{print \$1, \$2, \$3, \$4}" /srv/doubt-srl/redo.tsv | xargs -P 2 -L 1 /srv/doubt-srl/one.sh
