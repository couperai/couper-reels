#!/bin/bash
# vs.sh SHEET SHOT:t1,t2 ... : vertical test stills on one sheet
cd "$(dirname "$0")"; O=$1; shift; rm -rf vt; for a in "$@"; do n=${a%%:*}; node film/render.mjs --clip $n --w ${W:-540} --h ${H:-960} --times ${a#*:} --out vt/$n 2>&1 | grep -E "ERROR|error" | cut -c1-600; done
python3 - "$O" "$@" <<'P'
import sys,glob
from PIL import Image
F=[f for a in sys.argv[2:] for f in sorted(glob.glob(f"vt/{a.split(':')[0]}/*.jpg"))];I=[Image.open(f) for f in F]
if I:
    w=270 if I[0].height>I[0].width else 480;h=round(w*I[0].height/I[0].width);c=7 if w==270 else 4;S=Image.new('RGB',(c*(w+4),-(-len(I)//c)*(h+4)))
    for i,m in enumerate(I): S.paste(m.resize((w,h)),(i%c*(w+4),i//c*(h+4)))
    S.save(sys.argv[1],quality=88)
P
