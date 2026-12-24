#!/bin/bash
cd /home/claude/story3d
for pass in 1 2 3; do for s in raat board fac0 desk rang fac gate subah hall; do echo "== $s $(date +%T)"; node rv.mjs r $s 8400; done; done; echo ALLDONE $(date +%T)
