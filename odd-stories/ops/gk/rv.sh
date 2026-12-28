#!/bin/bash
# rv.sh SHOT... : vertical frames into vf/SHOT (resumable), two at a time
cd "$(dirname "$0")"; one(){ D=$(python3 -c "import json;print(round(json.load(open('clips.json'))['$1']['dur']*30)+1)"); for k in 1 2 3; do node film/render.mjs --clip $1 --w ${W:-1080} --h ${H:-1920} --from 0 --to $D --q .93 --out ${O:-vf}/$1 > vf_$1.log 2>&1; [ $(ls ${O:-vf}/$1/*.jpg|wc -l) -ge $D ] && break; done; echo "$1 $(tail -1 vf_$1.log)"; }; export -f one; mkdir -p ${O:-vf}; printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {}'; echo ALLDONE
