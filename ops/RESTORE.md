# Restore after a cloud environment reset (no keys in this repo)
1. Keys: user's latest keys .txt in /mnt/user-data/uploads/*Sarvam_key.txt -> /home/claude/.keys.env with GEMINI (free key in "Free Gemini Api key (...)"), GEMINI_PAID, CARTESIA, SARVAM, OPENAI (strip "your-"). Never print.
2. mkdir -p /home/claude/auto && cp ops/*.md ops/*.json /home/claude/auto/
3. Remotion: mkdir /home/claude/reel && cd it && npx -y create-video@latest --yes --blank --no-tailwind . && npm i && npm i @remotion/three@<same as remotion> three@0.170 @react-three/fiber@9 @types/three --legacy-peer-deps; mkdir src/auto; cp ops/reel_src/ReelAuto.tsx src/auto/; cp ops/reel_src/Root.tsx src/
4. mkdir -p /home/claude/series && cp -r ops/series/* /home/claude/series/ ; mkdir -p /home/claude/thumbs/oa && cp ops/thumbs/thumb_gen.py /home/claude/thumbs/oa/
5. Test: cd /home/claude/series; set -a; . /home/claude/.keys.env; set +a; python3 build.py specs/r66.json Test
