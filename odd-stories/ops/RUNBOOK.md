# ODD STORIES EXPLAINED - daily runbook (Ankit's instructions, 25 Dec 2026)
Channel: @OddStoriesExplained (YT UCe0rDpRSTKuctiRLExl6B2w), IG odd_stories_explained, FB page 1532243019981040.
POST ONLY through connector mcp__Couper_Poster_by_Couper_Ai_Technologies-59c14f22__* (ws:7). Never touch other workspaces.
## What Ankit asked
- 2 reels EVERY day on IG+FB+YT Shorts, each with cover + caption with emojis. 4+ long videos a week (16:9) on YT+FB, vertical framed version on IG.
- No pre-made topics. Each day look at 2-5 NEW videos from new / low-subscriber channels reaching lakhs/millions fast; study script, dialogue, storytelling, scene animation, motion graphics, editing. Take only the FORMAT; own topic angle, script, 3D. Never reuse clips, wording, characters.
- USA / English-speaking audience: US English, American accent (Gemini TTS Puck), suspense, true and sourced facts (open the source, not search snippets; hedge when partial). Not made for kids. No "POV". CTA: comment, share, follow. Show on screen what is said. New sets/camera each time, a little better every time.
- Emojis in every title/description/caption. Hinglish when talking to Ankit. Comment replies: draft, post only after his OK.
## TOPIC GATE (25 Dec 23:01, Ankit asked "ye konsi viral video ki story thi" - video 001 failed this)
Every new topic (long AND reel) must come from a specific reference video that is ALL of: uploaded in about the last 30 days, channel under ~20k subs, lakhs/millions of views (check with the watch-page fetch: viewCount, publishDate, subscriberCountText). Take its topic/curiosity area and format; write our own true, sourced story. No reference = no topic; say so honestly. In EVERY report give: reference title, link, channel, subs, views, date, and what we took from it.
References so far: Goldie Guy bjPVvVEf61E (6.63k subs, 1,151,465 views, 22 Dec); The What If Door AYGzlDV1W8s (10.8k, 1,110,567, 8 Dec); Nicely Corrected GsxTAGKZ9Mw (1.54k, 315,922, 15 Oct).
## LOOK v2 - use in EVERY video from 26 Dec on (Ankit sent 3 reference screenshots, 25 Dec 23:06)
Not prompt words: real render settings in full/look.py. After building a set: look.upgrade(wet=False/True); final frame: look.grade(img) before text/captions. Reference still: CHARACTER_LOOK_REF.jpg (look_test.py).
ALWAYS: procedural modeling, PBR materials, procedural noise, bump mapping, roughness variation, instancing/scattering, softbox key light, shadow mapping, practical + emissive warm lights (shops()), depth of field, bloom + colour grade.
WHEN THE STORY FITS (never force rain into a sunny or indoor scene): rain set = overcast light, wet darkening, puddles, ripples, splash crowns, backlit rain, stretched reflections, condensation, droplet trails, drip timing, wet cloth, warm light inside (look.rain(), look.drops(), wet=True); water shader/refraction; volumetric steam; particles.
Built so far: all ALWAYS items, wet darkening, puddles, ripples, splash crowns, rain, reflections. STILL TO BUILD when needed: window condensation + droplet trails, drips, wet cloth drape, volumetric steam, water refraction. Never claim one that is not in the frame.
Rain must move between frames (shift the rain mesh), so it is drawn in the compositor or its region is re-rendered; check render time first (2 CPU cores).
## CHARACTER LOCK
Hero = class Raccoon in lib.py, coat=None (orange raincoat, teal boots, grey fur, cream cheeks, black mask, black outline). sha of class: d3aa7c48d8260030. Never change proportions, colours or face; only pose, props, clothes on top (hat, scarf). Side characters = same raccoon in other coat colours. Compare each new video's stills with CHARACTER_LOOK_REF.jpg.
## LEARN AND IMPROVE (every run; every long must be better than the last)
Before each new script: post_stats of all earlier posts (YT views, CTR/impressions in Studio if reachable, avg view %, IG/FB watch time, shares, saves, comments), write numbers + ONE cause + ONE change in PERF.md, and apply that change. Weak first 3 s -> new hook; drop at X s -> cut/quicken that part; low CTR -> new thumbnail/title. Each new long also adds one visible upgrade (set, lighting, effect, camera, acting). In the report: last video's numbers, what we learned, what is new this time. If numbers are too few, say so, do not invent a reason.
## Slots (IST = US afternoon/evening)
Reels 23:30 and 05:30 (first day 02:30, 06:30). Long: Sun, Mon, Wed, Fri 22:30. YT/FB `long`, IG `reel` with ig frame (full/frame.py).
## Pipeline (/home/claude/odd; backup couperai/couper-reels odd-stories/ops)
full/: lib.py sets.py sh.py (3D, bpy venv full/bv) - rall.py 16:9 region render - rv.py vertical render (sensor_fit HORIZONTAL, CAM dict) - rcomp.py vertical compositor - raud.py audio/captions - final.py 16:9 compositor - aud.py sound - fa.py align - gfx.py 2D - cov.py cover text - th.py/thv.py thumbnail 3D.
tts.py: Gemini voice (keys read from his attached file, never print). Quota ~10 calls/day shared with other chats, resets 13:30 IST: put several scripts in one call with clear pauses.
New reel: write new script + new shots, still-check, render, sheet-check, STT check, freeze/black/silence check, cover = frames 0-1.
Publish: copy to /home/claude/couper-reels/odd-stories/{reels,00N-name}, commit, push, commit-pinned raw URL, file <100 MB. Run renders with nohup setsid; they are resumable; keep waiting in the foreground until finished.
## Log
- 001 long "The Button That Does Nothing" YT FI-4Q_RcQTI, IG DhYNb92gK3Q, FB 3132220757114925 (25 Dec)
- r001 elevator 26 Dec 02:30 ; r002 thermostat 26 Dec 06:30
- 26 Dec run: r003 pizza table 26 Dec 23:30 ; r004 sidewalk lines 27 Dec 05:30
  refs: wricy KCTuw9etyuw (2.47k subs, 3,391,671 views, 2 Dec) ; Why Though? sVUMDhk4Ims (2.34k, 4,661,811, 1 Dec) + WonkWise f8idmiin5x4 (291 subs, 774,687, 19 Dec)
- Other valid refs seen 26 Dec (re-check before use): Solo Economy 0I8iepyWgnA battery since 1840 (1.63k, 302k); The Hidden Workbench aOZ0tHn4seM blue honey (2.21k, 214k); Old World Lives VYuiB0seuag Arab met Vikings 922 (2k, 917k, long); Oddly Brutal noxyVE2zlqM knights (1.6k, 271k, long); Historically Amused iTp8XdqZv4w royal hygiene (1.5k, 221k, long)
- Research method that worked: vidIQ daily claim (20 credits = 4 searches) -> vidiq_outliers thisMonth, maxSubscribers 20000, short + long; then watch-page fetch in the built-in browser to confirm.
- Reel pipeline v2 (reuse): full/d26.py (sets kitchen(), counter(), pizza(), dio(), crack(), hardhat(); `still` / `go`), full/daud.py (audio+captions), full/dcomp.py (vertical compositor: rain2d, steam, grade), full/dcov.py. Night/indoor grade .8; daylight grade(im,.8,.30,.86).
Used topics: pizza saver, concrete control joints, crosswalk button, elevator button, fake thermostat, illusion of control
