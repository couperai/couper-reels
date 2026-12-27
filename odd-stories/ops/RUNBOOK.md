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
## STORY GATE (27 Dec 00:40: Ankit sent 7 storytelling/editing videos; "storytelling mein dam nahi")
References: pPFaGVmZjnA story pyramid (core theme -> event worth telling -> plot written backwards -> scenes -> moments); KejAgrFsHHE paint what you SEE/HEAR/FEEL, stress few words; IQB34k19V4c Hook + Identity -> Conflict -> Choice -> Change, open loops, pattern break, escalation, progress markers, stakes; A3ESexsIHuk guide the eye, cut what does not serve story, show don't tell, sound = half, rhythm; jA1lXwAwnEo sound tails (reverb/echo), music stops on impact and comes back DIFFERENT, no dead silence in intro, no repeated shots, slow push-in for tension; tsGB-DIwZbo own palette/texture, avoid AI look (all smooth, flat), 12-18 fps stylised motion; g9xoKm5DEeU plan every line -> visual first, first draft = 60-70%, then a real revision pass.
What was wrong in 001-r004: narrated facts, nobody wanted anything, no stakes, answer given too early, reel joined by "and then", raccoon only reacted, CTA = 19% (pizza) and 27% (sidewalk) of the reel, three separate mini-topics in the long video.
### Write in this order
1. CORE: one feeling/theme in one word. 2. EVENT worth telling (the single moment everything leads to). 3. Write BACKWARDS from it; drop every fact not needed. 4. WHO wants WHAT and what they lose. 5. Beats joined only by BUT / SO (never "and then"). 6. Hide the answer: open a question in line 1, close it late, open the next before closing. 7. Each scene has one MOMENT (an action, a look, a sound). 8. End = something CHANGED + a last line that sends you back to line 1. CTA grows out of the story, max 4 s in a reel, still asks comment + share + follow.
Raccoon is a CHARACTER with a want and a mistake, not a presenter. His scenes are clearly play; every factual claim stays true and sourced. Never invent motives, quotes or feelings for real people.
### Score /100 (self-score, write it in the log; do not voice or render below 90; rewrite max 3 times, else new topic)
Hook + question gap 15 | who wants what 15 | stakes/conflict 15 | but/so chain 10 | loops: reel new question or turn every 5-8 s, long every 15-30 s 15 | twist 10 | see/hear/feel scenes 10 | payoff + change 10
Score strictly: quote the exact line that earns each point; no line = 0. It is our own yardstick, not a promise of views; the real score is skip rate and retention, so compare both in PERF.md each run and fix the rubric if they disagree.
Baseline: 001 long 54, r003 pizza 54, r004 sidewalk 45.
### Edit gate
Line-by-line visual plan before 3D. One clear focus point per shot, eye stays near the same spot across cuts. Hold a shot until it is understood, then cut. No shot repeated without a new meaning. Show it, do not caption it twice. Music drops out on the turn and returns with a changed layer. Every cut-off sound gets a tail. Mid-high dip under the voice. Watch the first draft fully and list at least 5 fixes before publishing.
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
- 27 Dec run: 002 long "The King Wants His Gold" (Ibn Fadlan) 27 Dec 22:30, self-score 93 ; r005 blue honey 27 Dec 23:30, 90 ; r006 Oxford electric bell 28 Dec 05:30, 91
  refs: Hidden Workbench aOZ0tHn4seM (2.23k, 214,247, 19 Dec) ; Solo Economy 0I8iepyWgnA (1.63k, 302,932, 30 Nov) ; Old World Lives VYuiB0seuag (2.03k, 930,210, 8 Dec)
- vidIQ credits empty: research by YouTube search + channel pages through fetch in the built-in browser.
- Pipeline v3 (reuse): full/d27.py (reel sets), d27l.py (38 long shots), d27aud.py honey|bell|long, rc27.py vertical, lc27.py 16:9 (`go START END out`, two halves in parallel, ~6 min), cov27.py/txt27.py thumb, frame27.py IG frame. Then join, one encode at 3500k (<100 MB), mux audio.
- TTS: SAFETY refusals -> smaller chunks. Daily limit over -> gemini-3.8-flash-tts Puck (cut the spoken instruction by alignment). stt.py go() returns a LIST per clip: join it, printing only item 0 looks like missing speech; 429 = wait 40 s.
Used topics: blue honey, Oxford electric bell, Ibn Fadlan and the king's gold, pizza saver, concrete control joints, crosswalk button, elevator button, fake thermostat, illusion of control
