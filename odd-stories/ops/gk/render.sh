#!/bin/bash
# bash render.sh [FPS] : renders every code clip that film.json uses. Safe to stop and start again. Run in the foreground.
cd "$(dirname "$0")"; F=${1:-30}; rm -rf lock; mkdir -p lock clips
L=$(python3 -c "import json;print(' '.join(dict.fromkeys(s['src'][5:] for s in json.load(open('film.json'))['shots'] if s['src'].startswith('code:'))))")
w(){ for c in $L; do [ -f clips/$c.mp4 ] && continue; mkdir lock/$c 2>/dev/null || continue; D=$(python3 -c "import json;print(round(json.load(open('clips.json'))['$c']['dur']*30))")
for k in 1 2 3 4 5; do node film/render.mjs --clip $c --w ${W:-1920} --h ${H:-1080} --from 0 --to $D --out cf_$c > log_$c.txt 2>&1; [ $(ls cf_$c/*.jpg 2>/dev/null|wc -l) -ge $D ] && break; done
ffmpeg -y -v error -framerate 30 -i cf_$c/f_%05d.jpg -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p clips/_$c.mp4 && mv clips/_$c.mp4 clips/$c.mp4 && rm -r cf_$c; echo "$c done"; done; }
w & w & wait; echo ALL CLIPS READY
