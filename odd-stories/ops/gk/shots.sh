#!/bin/bash
# bash shots.sh V1 H1 ... : one test picture per set shot (stills/NAME.jpg). LOOK at them before rendering.
cd "$(dirname "$0")"; for c in "$@"; do node film/render.mjs --clip $c --w 960 --h 540 --times ${T:-1.5} --out stills/_$c | grep -E "ERROR"; mv stills/_$c/*.jpg stills/$c.jpg; rmdir stills/_$c; done
