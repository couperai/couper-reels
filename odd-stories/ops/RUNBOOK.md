# ODD STORIES EXPLAINED - daily runbook (Ankit's instructions, 25 Dec 2026)
Channel: @OddStoriesExplained (YT UCe0rDpRSTKuctiRLExl6B2w), IG odd_stories_explained, FB page 1532243019981040.
POST ONLY through connector mcp__Couper_Poster_by_Couper_Ai_Technologies-59c14f22__* (ws:7). Never touch other workspaces.
## LOCKED TEMPLATE (1 Jan 2027 22:20, Ankit: "lock kar do template and video aur aise hi sare videos me chahiye"). Every short, FB short and long. Overrides any older look/character rule below
Reference = w2/Bank_Film_New_Look_Preview.mp4 (ch0 opening, ch3 Cookie Jar, ch11 Loans). These three chapters are FINAL: do not redo them.
1 CHARACTERS: only the game cast (gk/film/man.js + crew.js + cast.js, models gk/hum2, builder mh/mkman.py). Real proportions, five-finger hands that really hold things, blinking, face acting. New person = new entry in PPL in mkman.py. NEVER capsule/doll people (dol.js, old dcx passengers, old ndl pilot).
2 LOOK: same warm teal/orange/cream sets, soft window light, real materials, shallow focus, bloom, logo top right, yellow-word captions in the lower shade, big word labels only for the key idea.
3 OPENING: frame 1 is the event, hands doing something. Long films follow STORY.md "FIRST 60 SECONDS"; shorts have the thing in motion at 0.0 s.
4 PICTURE = WORDS: each line shows exactly what is said; new shot every 1-3 s in hooks, 2-5 s later. Simple words, everyday objects (cookie jar = bank).
5 VOICE/SOUND: Gemini Puck, US accent, effects never over a word, ear.py check.
6 Raccoon only at the end for the question, or as detective.
7 The STORY, sets, props and camera angles are new every time; only the template stays. Improve it a little each time, never below this level.
8 If gk/hum2/*.bin are missing: rebuild with mkman.py (ops/hum2/README.txt).

## NEWEST PLAN (30 Dec 2026 23:07, Ankit; starts 31 Dec). REPLACES "2 reels a day + 4 longs a week" everywhere below
- **POST TIME (Ankit, 1 Jan 2027 19:21): shorts go out in the evening, 20:30 IST (10:00 New York, 07:00 Los Angeles), NOT 05:30.** 22:00 is his second choice. Longs stay at 22:30 IST. Everywhere below and in the daily prompt, '05:30' now means 20:30 of the same date.
- **CHARACTERS (Ankit, 1 Jan 19:21): no capsule people with floating ball hands. All people = the rigged game cast** (gk/film/man.js + crew.js + cast.js, data gk/hum2, builder mh/mkman.py, MakeHuman CC0): bill, thief, mia, leo, ava, sam, zoe, ben. put(man,t,{x,z,fl,ry,lean,head,look,m:{smile,open,browUp,browIn,browDn,sad,oo,wide},L/R:{to,dir(fingers),palm(where the palm faces),curl:open|flat|fist|point|pen|grip|cup|[5],hold:palm|pinch|index,pole},legs,knees}); targets are world coordinates. New person = a line in PPL (mkman.py) + colours in cast.js. Never use dol.js for people again; dcx.js passengers and the ndl pilot of the Needle story get the new cast from Part 3 on.
CADENCE: 1 short a day, 1 long a week (16:9, 20-25 min). One true story per week.
FLOW: 7 daily shorts tell about the first HALF of the story > Friday 22:30 IST the full story goes up on YouTube (also FB long) > new story starts.
WEEK 1: 31 Dec 05:30 = foil (single short, already queued). Story 1: Part 1 = Fri 1 Jan 05:30 ... Part 7 = Thu 7 Jan 05:30. LONG SLOTS (his yes, 31 Dec 21:59, wins over the 8 Jan date in the run message): Fri 8 Jan 22:30 = BANK FILM (w2/); Fri 15 Jan 22:30 = The Needle Lied. Needle Parts 1-7 all say January 15. Bank story shorts Part 1 = Fri 8 Jan 05:30 ... Part 7 = Thu 14 Jan. No long on Fri 1 Jan.
SLOT: 05:30 IST (= 7 pm US East). After a week compare with another slot.
ORDER OF WORK: a) topic gate + research from 5+ good sources, fact sheet with links b) STORY.md five lines + does it fit? needs a real person, a loss, a clock, a midpoint reveal, enough for 20-25 min. If not, drop it c) beat sheet of the WHOLE long first d) cut points for 7 shorts up to the midpoint reveal e) then scenes. No short is written before c.
EACH SHORT: 25-35 s; understandable to someone who missed all other parts; has its OWN small payoff, then one bigger question left open. Never a bare teaser: that kills watch time and trust. Part number small on the picture ("Part 2 of 7") and on the cover with the story name; the hook stays bigger than the part number.
REDIRECT (true wording only): before the long is up "Full story this Friday on our YouTube channel, Odd Stories Explained"; when it is up "Full story is on our YouTube channel". YT: channel name + description link, after Friday add the long's link to all 7 descriptions and as related video. IG: caption links are not clickable, so name the channel @OddStoriesExplained and keep the link in bio. FB: link in caption or first comment.
VERSIONS: V1 = YouTube + Instagram (same file). V2 = Facebook: own opening line, own first 8 s (FB loses half between 3 and 8 s), larger captions, own cover text. Judge both by the drop-off curve weekly.
TEST 4-5 TIMES per short, write the result of each round in the log: 1 script (story_check + 5 hooks) 2 stills of every scene 3 rough cut on mute: is it clear? 4 hookcheck + 3-8 s 5 final ear.py + frame sheet + phone size. A failed round = fix and repeat. Not ready in time = say so, never post half-made.
LONG: 3,200-3,900 words at ~155/min; built in stages through the week (script by day 2, voice day 3, scenes days 3-7, checks day 8), sets shared with the shorts but NEW cameras and scenes, second half of the story exists only here. Peak every 2-3 min. Vertex cap Rs 150 for the long.
SIMPLE COMMENTS: reply without asking; complaints/business: ask.

## START HERE (30 Dec 2026 22:40, Ankit): formulas, ears, no slop
Before writing ANY script read STORY.md and follow A-G. Checks: `story_check.py` on the script, `ear/ear.py FINAL --script script.txt` on the finished file (offline: CED-small sounds, Parakeet words, FFmpeg loudness; setup: pip sherpa-onnx + the 2 models from k2-fsa releases asr-models / audio-tagging-models into ear/).
ear.py found masked words on 30 Dec ("eight tiny grooves" heard as "18 glues"): music/effects too loud. Fix = `full/vfwd.py` (duck mix under speech 8 dB, lay clean voice on top); use it for every final mix. Loudness range was only ~2.3 LU: plan real quiet before reveals.
ear.py hears files we have; it cannot pull audio out of YouTube links. For links: transcript panel in the browser + frame sheet.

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
## GAME-FILM PIPELINE v5 (29 Dec 00:57, Ankit sent Game_Film_Guide PDF, prompt guide PDF, Game_Film_Kit: "ab next films is bases par he banenge") - DEFAULT for every reel and long
- Engine: three.js kit copy /home/claude/odd/gk (film/*.js sets, clips.json durations+exposure, film/rac.js = raccoon 1:1 from the Blender class). Stills `vs.sh OUT SHOT:t1,t2`; vertical frames `rv.sh SHOT...` -> vf/SHOT (resumable, 2 at a time, about 1-3 s a frame; one rv.sh at a time). Compositor template full/rc29.py, sound full/d29aud.py, covers full/cv29.py + cvt29.py.
- One line = one scene that shows exactly what is said; new shot every 1-3 s; scene table first. Set order: shape, material, light, fog, particles, camera, bloom/grade last; one upgrade at a time. Exterior shots: cam.near 2-3 (near .05 made the land flicker over the sea). `.visible` must be a real boolean (!!).
- Game HUD of our own design (counter, meter, item slots, place name on a new set, one big word after the line). Never copy a real game's logo, font or screen. No real faces, no brand logos, no invented facts, dialogue shortened note. No repeated scene.
- Long: 4-7 sets per 10 min, 3+ shots a set; about 80% code, 10-12% own/licence-free real footage, 8-10% Vertex photos.
- VERTEX (29 Dec 01:05): only voice and photos, never Veo. Helper outside this repo (never commit/print key). Hard cap Rs 150 a film, always report spend at the end. Covers/thumbnails now = Vertex image (raccoon reference attached, "no text, no logos") + our own text. Image models miscount: COUNT objects in the picture and fix by code if wrong.
## 5+ HOOKS RULE (29 Dec 00:57) - short AND long
Write at least 5 hook variants. The first 3 s must make a viewer feel: "if I skip I will know less / miss the trend / my friends will laugh that I did not know". Judge which one most people would watch to the end (panel judge d29/hookjudge.py when free quota is there; else own judgement and SAY SO). Log all variants with the choice. Only true claims.
## VIRAL RULE (29 Dec 00:57)
Topic = small foreign channel's video that took off in the LAST 24 HOURS (fallback: last few days, say so). Recreate in our own script, story, set, characters, with more spice (stakes, twist, humour). Same rule for longs. Check transcript/comments language: say honestly if the audience is not foreign.
Used 29 Dec: Arkavon 3oDZaXSwBXc (1.89k subs, 3.48M, 27 Dec; audience largely Hindi) -> r009 plane; electrical explained AbhdQFjEnKY (527 subs, 268k, 24 Dec) -> r010 battery. Free for longs: Mach Mechanics 6xiEMcAeVzQ "Why planes can't fly higher than 40,000 ft" (17.3k, 2.58M, 26 Dec).
## GROWTH MODE until 1,000 subscribers (Ankit, 29 Dec 18:06) - MAIN TASK of every run
His words: work daily on the 3 s hook of shorts and the first 30 s of longs, grab attention, raise average view duration; focus on hook, middle story, climax, writing and sound design; he will close the channel if nothing changes. 6 subs on 29 Dec.
Honest data (29 Dec): small channels with one hit: 150k views = 447 subs, 320k = 401, 346k = 784, 280k = 557. So about 1.3-3.7 subs per 1,000 views: 1,000 subs needs roughly 300-700k views, or a better reason to subscribe. Say this, promise nothing.
WRITING ORDER (time goes here, not into more 3D): 1) idea = one impossible-looking true picture. 2) title + thumbnail first; if they are not strong, new topic. 3) hook. 4) climax. 5) middle. 6) last line.
- LONG first 30 s: 0-5 s show exactly what the thumbnail shows and say it; 5-14 s remove the obvious explanations ("No bomb. No crash.") and name the strange cause; 14-21 s open the big question + give the viewer a job ("see if you can spot it before he does"); by 25 s the story starts. NEVER give the ending in hook, title, description, caption or thumbnail (v1 of 004 said "everybody is alive": closed the loop, judge 42% at 30 s vs 58% for v2; simulated, one run).
- MIDDLE: every 15-20 s a new turn joined by BUT/SO; explaining is allowed only while a visible threat runs (countdown "BUTTON IN 1:28"); one running joke or object (pudding) that returns at the end; cut any line that neither raises danger nor answers a question.
- CLIMAX: the longest quiet build, all layers drop out just before the turn, then the release; answer the question from the first 30 s here, not earlier.
- SHORT: 3 s = event in frame 1 + full strange fact in 8 words; new question at 7-8 s (FB retention of r008 falls most between 4 and 8 s); payoff in the last 15%; last line loops.
- SUBSCRIBE reason: tie it to the promise ("one odd true story every day"), after the payoff, never before.
- SOUND: sound for every object seen, silence before the turn, ticking under a countdown, one sound motif per story, no impact ON a word.
- EVERY RUN: Studio first (stayed %, avg view duration, retention curve, CTR, subs gained per video), write one sentence "what lost them and at which second", change ONE thing for the next video, log prediction vs result.
- THUMBNAIL: one strange object the eye finds at once (red circle allowed), question text of 4 words or less, bright, title gives the cause and not the answer; make 3 concepts, view at 120x68, keep a reserve for a swap if CTR is low.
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
## HOOK GATE (28 Dec 12:40: Ankit sent r006 screenshot, 3.7% stayed / 96.3% swiped, about 81 shown). A reel that fails any line is NOT published
What was wrong in r006: first spoken line was a riddle ("Put the screwdriver down"); the text said BATTERY but the object on screen looks like a glass jar with bells; dark set, glass over the face; the picture almost stopped at 2-4 s. r005 also stopped at 3-4 s. The two best reels (pizza, sidewalk) showed an everyday object the viewer owns and kept moving.
1. Frame 1, sound OFF, under 1 s: a stranger can name the object and say what is wrong with it. If the object needs explaining, change the topic or show its familiar cousin first (a phone, a car, a pizza).
2. Something HAPPENS in the first second (falls, breaks, bursts, is grabbed), already in motion on frame 1. No standing-and-looking pose.
3. First spoken line = the full strange fact in 8 words or less, with "you/your" when true. No riddle, no command without context, no year or place first.
4. Text on screen max 4 words, says the same thing as the picture, not a label the picture does not prove.
5. New shot or new event by 1.5 s and again by 3 s. hookcheck.py must show no dead half second in the first 4 s.
6. Bright, high contrast, one big subject filling the middle; nothing in front of the face.
7. Write 5 hooks, mock the first frame of the best 2 as stills, view at phone size, pick one. Topic itself: prefer things Americans use daily.
EVERY RUN, FIRST STEP: open YouTube Studio yourself in the laptop's built-in browser (channel UCe0rDpRSTKuctiRLExl6B2w, each Short -> Analytics -> Engagement -> How viewers engaged) and log stayed/swiped for all Shorts in PERF.md BEFORE choosing topics and hooks (Ankit, 28 Dec 12:43: "khud check kar lo"). Laptop offline at 12:43. Only if it is still offline, say so in one line.
Measure on YouTube: stayed-to-watch. r006 = 3.7%. Log it for every reel (ask Ankit for the Studio screenshot if Studio is unreachable) and compare hooks.
## THUMBNAIL GATE (28 Dec 00:05, Ankit asked to study thumbnail tutorials + comments and apply)
Studied: Aprilynne Alter KE4zqD0ONDI, vidIQ Yv6RLQv889M, Isaac mI7cq4uHCZ4, Dill Toma F86G7_SEiHA; comments also of HimanshuG 9_7q6vUaRsM, Dan the creator xHWDOxcNKEs, YouTube Insider HP-rqigfw2s.
1. Start from what the viewer should WONDER and FEEL, not from what to show. 2. Text must not repeat the title: thumb asks, title gives context. 3. Max 3 words (4 rarely), 3 or fewer focal points, plain background (teal behind the orange coat), no busy patterns. 4. Moment BEFORE the outcome + visible stakes. 5. Odd camera or odd situation (pattern interrupt), not a shocked face for its own sake (many commenters dislike that). 6. TV 50% test: cover the bottom half, must still make sense; faces and text in the top part. 7. Shrink to 168x94 and 100x56 and view in grey; emotion must still read. 8. Nothing important bottom right (duration stamp); text never over a face or ears. 9. Look at a few references, preferably from outside the niche; do not copy one. 10. Render 2-3 different concepts, compare on a dark feed, keep the runner-up for a swap or A/B test (A/B needs enough views).
Tools: full/th28.py (bagview, secret, grip, shout, circlet, tunnel), full/thx28.py (grade + text). 002: B "DON'T TELL HIM" live, A inside-the-bag "4,000 COINS?" in reserve. Decide a swap on CTR only after enough impressions.
## Slots (IST = US afternoon/evening)
OLD, see NEWEST PLAN at the top. Reels 23:30 and 05:30 (first day 02:30, 06:30). Long: Sun, Mon, Wed, Fri 22:30. YT/FB `long`, IG `reel` with ig frame (full/frame.py).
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
- 28 Dec run: 003 long "He Smuggled These Bugs" (Thiery de Menonville, cochineal, 1777) 28 Dec 22:30 ; r007 candy/carmine 28 Dec 23:30 (post 175) ; r008 white-painted trees 29 Dec 05:30
  refs: The Hidden Workbench DYmmqWC-X0w (2.27k subs, 421,819 views, 3 Dec) ; WonkWise A3NkRjKLw74 (386 subs, 205,523, 25 Dec)
- Pipeline v4 (reuse, newest): full/d28.py (reel sets: bug, pad, crate, gummy, magn, label, desert, checkpoint, deck), d28t.py, d28l.py, d28aud.py candy|tree|long, rc28.py (vertical: ZB framing, PUN punch-ins, shake, big hook text), lc28.py (16:9; REWIND, reused shot), cov29.py k:t (cover from a real frame), th29.py/thx29.py thumbnails + c.jpg gate sheet, frame28.py IG frame. chain.sh = one queue on 2 cores, about 9 s a frame at 6 fps: start renders before 14:40.
- STUDIO PATH: browser may be signed in as another of his Google accounts. youtube.com/account -> avatar -> Switch account -> Odd Stories Explained; studio -> Switch account -> channel; wait 20-25 s; read tab-interest_viewers, tab-reach_viewers, tab-build_audience. ALWAYS switch back to Hidden Ledger and verify.
Used topics: cochineal/carmine candy, Thiery de Menonville heist, white-painted trees/frost cracks, blue honey, Oxford electric bell, Ibn Fadlan and the king's gold, pizza saver, concrete control joints, crosswalk button, elevator button, fake thermostat, illusion of control
- 29 Dec 02:00: r009 plane (DON'T PULL HARD; land a plane, Florida 2022) for 29 Dec 23:30, r010 battery (IT'S 6 BATTERIES; missing A battery) for 30 Dec 05:30, both v5 game-film. 179 IG long posted, 181 tree queued 29 Dec 05:30. NEXT: long for Wed 30 Dec 22:30, reels from 30 Dec 23:30.
- Posts: 194 plane (29 Dec 23:30), 195 battery (30 Dec 05:30). Vertex spend for both: Rs 25 (5 calls, own ledger at Rs 100/$). The 29 Dec 14:10 run must NOT remake these two reels: check posts, Studio, stats, comments, judge the new style honestly, and build the Wed 30 Dec 22:30 long with v5 + 5 hooks + viral rule.
- 29 Dec 14:10 run: 004 long "One Click" (China Airlines 006, 19 Feb 1985, NTSB/AAR-86/03; airline not named) for Wed 30 Dec 22:30. Ref Mach Mechanics 6xiEMcAeVzQ (18.6k subs, 3.24M views, 26 Dec). 6 hooks judged (panel: "This plane landed like this" 72%, "wheel turns by itself" 70%, "one click" 70%, "upside down" 48%): used 1 + 3. Set gk/film/jet.js (jumbo, cloud deck, flight deck, cabin, hallway, ramp); wide frames `W=1920 H=1080 O=wf ./rv.sh`, about 1 s a frame effective, 6,800 frames = 2 h; compositor full/lc30.py, sound d30aud.py, thumb th30.py/thx30.py (Vertex), cuts d30/cuts.py. Lesson: impacts placed ON a word mask it (STT heard "wait" for "light"): put booms/whooshes just before the word. X2/W3 re-rendered after seeing captions/fog over the subject.
- Used topics add: land a plane 2022, missing A battery / 9V cells, 747 autopilot 1985 / coffin corner. Next run (30 Dec 14:10): 2 reels for 30 Dec 23:30 and 31 Dec 05:30; the Wed long is DONE. Next long Fri 1 Jan 22:30.
- Posts: 220 long YT+FB, 221 IG frame (both 30 Dec 22:30). Vertex Rs 34 (voice + 2 thumbnail images).
- 29 Dec 18:10-19:00: 004 rebuilt before release: new first 21 s, countdown, new title/thumbnail (C2 "IT FLEW LIKE THIS?", reserve thumb_v2_alt "DON'T"), ending removed from texts. Files 004-jet/*_v2. Vertex total for 004 Rs 72.
- 220 = YouTube only now; 221 cancelled (old caption could not be replaced: update_post does not change per-platform captions, so cancel and schedule again). New FB + IG posts scheduled 30 Dec 22:30 (see list_posts).

## HOLD CHECK (user reference 29 Dec 2026, @afrozcreate reel Dhh-MmYRVOg; captions read, audio not heard)
Write these lines, with second marks, BEFORE any scene is built. One FAIL = rewrite the script, not the visuals.
- **H, hook with curiosity (0-3 s):** line 1 must put a QUESTION in the viewer's head. A bare fact ("this is six batteries") is a FAIL unless it makes them ask why/where/how.
- **O, open a loop (short: by 5 s, long: by 20 s):** say or show one exact thing they get only at the end. Never give the ending away.
- **L, layer relatability (whole middle), three parts:**
  1. real-life moment of the viewer ("you", their remote, their seat): short by 8 s, long by 40 s, then once per chapter.
  2. RE-HOOK after every key point: a new question before the old answer gets cold (short: every 6-8 s, long: every 25-40 s).
  3. WOW moment: one line that breaks what they believed (belief -> "actually..." -> why). At about 60-75% of the film.
- **D, deliver the payoff:** answer the exact H/O promise, in the last 15-20%, clearly, before the CTA. Curiosity with no answer loses trust.
Table to fill in script.py as a comment: letter | line | start sec | PASS/FAIL.

Audit of films already made (own judgement, not data):
- plane r009: H pass, O pass ("how do you land?" 9.9 s, late), L pass (viewer is in the seat), wow pass (teacher never flew it), D pass.
- battery r010: H WEAK (fact), O LATE ("where is A?" 9.3 s), L LATE (own remote only at 27.9 s), D pass. Better line 1: "You've used double A. You've used triple A. So where is single A?"
- long 004: H/O pass, L WEAK (viewer's own moment is thin until the seatbelt line), re-hooks ok, wow pass, D pass.
Compare: r009/r010 = before HOLD. Reels from 30 Dec 23:30 = after HOLD. Judge on stayed %, avg view duration, retention at 4-8 s.

## 30 Dec 2026: ACTING LAYER + HOLD reels (template for next reels)
Ankit 13:29: longs/shorts cadence stays (4 long a week, 2 shorts a day); work on story, hook, CHARACTER and ANIMATION because people skip; use the render keywords.
- film/act.js = keyed poses with overshoot, squash on hits, ear drag, breathing, eye darts, auto blink. Use it for EVERY raccoon scene. Raccoon close to camera, face fully visible, props BELOW the face, table free for captions.
- Sets film/pencil.js (workshop) and film/foil.js (kitchen, rolling mill, twin raccoon coat teal). Compositor full/rc30r.py, sound full/d30raud.py, covers cv30r.py + cvt30r.py. Text strip only in the top 200 px; captions capL/capB.
- Hook picture must show the ODD THING itself readable without labels (foil v1 had two equal greys: rebuilt).
- r011 pencil (post 251, 30 Dec 23:30), r012 foil (31 Dec 05:30). Topic format from Sepia Engeneering / Encajando Piezas "how did they make it" trend.
- PREDICTION: stayed 65%+ and avg view over 70% (tree: 61.4%, 66%). Compare on 31 Dec / 1 Jan.
- Shared YouTube API quota ran out on 30 Dec before 13:30 IST; it came back after 13:30. Reply/check after 13:30 when 403 quota appears.

## 30 Dec 2026 (15:03) USER RULES: DROP-OFF CHECK + RACCOON PLACE (overrides older "raccoon in every shot" rules)
1. DAILY, before writing new shorts: for the last 2 shorts read WHERE people leave.
   - Facebook: per-second curve from post_stats. Instagram: 3 s skip % and avg watch. YouTube: Studio > video > Analytics > Engagement (stayed %, curve; curve needs up to 2 days). Switch the laptop browser back to Hidden Ledger afterwards.
   - Write the seconds in PERF.md, name what was on screen there, and fix exactly that beat in the next 2 shorts.
   - Baseline 30 Dec: FB 100% till 3 s, half gone by 8 s (pizza 81>44, sidewalk 88>55, candy 65>30, tree 87>53, plane 89>67, battery 87>54), flat after, second fall at the closing request. IG skip 39-47%. YT stayed: tree 61.5, pizza 59.9, plane 21.4 (worst).
   - So: 4-8 s must hold a NEW event or a new question, never a talking face. Closing request short.
2. RACCOON: only at the END to ask the question, or as DETECTIVE (hat + magnifier) in a mystery / thinking moment that explains the story. Never in the first 10 s, never on the cover or first frame. Everything else = objects acting out the script, close, filling the frame.
3. This is a TEST: whether he causes the skips is not proven (tree and pizza had him and did best). Compare pencil/foil with tree 61.5% / pizza 59.9% after 24 h and report honestly.
4. Ordinary friendly comments: reply without asking. Ask only for complaints, controversy, business.
5. Look: post:{ao,R,z0,z1} contact shadow + depth of field focused on the prop, light shafts, warm bokeh.

## LOG 31 Dec: WEEK 1 "THE NEEDLE LIED" (used topic: Cessna 188 Pacific rescue)
- Part 1 scheduled 1 Jan 05:30 IST: post 290 (IG+YT, w1p1-needle-yt), post 291 (FB, w1p1-needle-fb). Commit 06f557b in couper-reels.
- Pipeline: w1/script.py > voice.py > alb.py (al.json) > gk/film/ndl.js + clips.json L1* > rv.sh > w1/aud.py (sound+voice mix) > w1/rc.py covers | yt go | fb go > ffmpeg 8M (GitHub cap 100 MB) > push > schedule.
- Fixed in tests: splash clump, smiling pilot (frown now default), FUEL under caption, "WAIT..." overlay removed.
- Long: beat sheet in w1/BIBLE.md, Act 1 draft in w1/long_act1.md. 1 Jan: Act 2 + 3 and the fact checks listed at its end.
- NEXT part 2 "88 strangers" for 2 Jan 05:30 IST. Put the long's link into all 7 descriptions once live.

## 31 Dec 21:03 USER REQUEST: 15 MIN BANK FILM (w2/, "THE BANK ROBBERS WHO NEVER TOUCHED THE MONEY")
- He asked for it himself, incl. link to the current bank hacks (21:08). Script + facts + 7 shorts plan + opening 0:43 done and sent: w2/BIBLE.md, script.py, shorts.md, Bank_Film_Opening.mp4 (gk/film/vlt.js, clips O1v-O8v, frames gk/lf).
- Render speed measured: ~1,315 frames of 1080p in ~26 min = ~0.85 frames/s. 14.8 min film = ~26,600 frames = ~9 h of render. Do it chapter by chapter in the daily runs.
- ANSWERED (yes, see below). Was: which long goes 8 Jan. If he picks the bank film for 8 Jan, change "January eighth" in every Needle part (voice line s, end card, captions of posts 290/291) to the 15th. No answer = Needle 8 Jan, bank film 15 Jan.
- Re-check the December news lines on publish day.

## 31 Dec 21:59 HE SAID YES: BANK FILM = FRI 8 JAN 22:30 IST. THE NEEDLE LIED LONG = FRI 15 JAN 22:30 IST.
- Part 1 re-voiced to "January fifteenth": posts 309 (IG+YT) and 310 (FB); 290/291 cancelled. ALL Needle parts 2-7 must say January 15.
- He asked how 2 longs a week would be. Advice given: one until the first big film is out, then try 2 (one big + one 6-8 min). Follow his answer.
- Jet long (post 220, HKce6TNTeTw): Studio 31 Dec 22:02: 3.0K impressions, CTR 10.4%, 429 views, avg 0:50 of 4:10, 91% Suggested (Airbus Beluga Level Up 25.9%). New thumbnail thumb_v3 "DON'T" (button + ocean in the windshield, no raccoon) set 31 Dec ~22:03. COMPARE CTR before/after on 2 Jan: if clearly below 10.4%, put thumb_v2 back and tell him. Thumbnail images cost Rs 21.
- LESSON: longs lose people, not clicks. First 60 s of the bank film matter most.

## 31 Dec 23:51 HE ASKED: New Year element in the 1 Jan reel. DONE.
- Part 1 now = posts 313 (IG+YT) and 314 (FB), files w1p1-needle-*-ny (commit c63084d): last 2 s raccoon cheers, "Happy New Year!", confetti + fireworks, "HELLO 2027!". 309/310 cancelled.
- ONLY for Part 1. For Part 2 start from w1/old/rc_before_ny.py, aud_before_ny.py (no New Year code); ndl.js shot S has a cheer key at 5.19 s.

## LOG 1 Jan 2027, 14:10-16:30 IST (daily run)
- Posts 313/314 (Needle Part 1) went out 05:30; YT thumbnail set by hand 14:12 (quota 403 at 05:30; expect the same daily, set after 13:30). Comment id 43529 fails with YouTube 400 twice (text "@OddStoriesExplainedoh"): leave it, do not retry.
- Needle Part 2: queued 342 (IG+YT) and 343 (FB) for 2 Jan 05:30. Folder w1/p2 (script, voice, aud, rc, cv). New set gk/film/dcx.js (trijet, cabin, flight deck, radio, map, window row), ndl shots U, J, S2. Test rounds: 1 script ok 2 stills: seat backs hid faces, map under wood, sea stripes (AO over far sea -> PT.ao=0), cover wing touched the sea -> redone 3 rough: pilot tag wrong, brows on cap, map crop 4 hookcheck: FB dead at 3.0 s -> two punches, now none 5 ear 97.0 / 95.7 % (only "he's" heard as "it's", numbers), static moved off the word.
- FOR PARTS 3-7 copy w1/p2 rc.py + aud.py + cv.py as the template. Dolls for any set: gk/film/dol.js (doll(i,{cap,kid,santa,stache,apron,mask}), face()).
- BANK FILM: voice for all 13 chapters done (w2/v/cN.wav, cleaned fN.wav, al.json keys cN; index 12 "YOUR LINE" still needs alignment, count mismatch 160/162), total about 15:36. Chapter tools: ca.py N (sound), ch.py N still|go (picture). Index 3 COOKIE JAR = set ckj.js clips KA-KI; index 11 WHY NOT THE LOANS = set lon.js clips NA-NF.
- BANK SCHEDULE to make 8 Jan 22:30: open + idx 3 + idx 11 = 2:40 of 15:36. Left idx 1,2,4,5,6,7,8,9,10,12,13 = about 13 min. 2 Jan: 1+2. 3 Jan: 4+5. 4 Jan: 6+7. 5 Jan: 8+9. 6 Jan: 10+12. 7 Jan: 13 + join + thumbnail + checks. About 50-70 min render per 2 chapters. Behind by more than 1 chapter on 5 Jan = tell Ankit that day.
- Known rbox() trap: it bevels OUTWARD by about r*.45, so planes laid on a box need +.02 or they vanish.
- 15:50: w2/ch3.mp4 (1:03) and w2/ch11.mp4 (0:53) finished and checked (ear 98.5 / 100 %). Index 12 aligned too (al.json c12). At the final join: lighten the caption shade in ch.py (GR .62 -> .45) and re-run both. Spend so far: w1 Rs 43.7, w2 Rs 47.5.

## LOG 1 Jan, 19:21-21:30 IST (Ankit: real characters, evening posting; 19:38: jet AVD 0:51)
- 342 / 343 moved to 2 Jan 20:30 IST. Parts 3-7: 20:30 on their own dates. Part 1 captions said "Part 2 tomorrow": still true.
- Bank film people rebuilt (ckj.js, lon.js use crew.js). Capsule versions kept in gk/old and gk/old/lf_caps.
- NEW OPENING (w2/openv.py, al.json c0, set gk/film/hck.js clips PA PB PC PD + ckj shot O = PF; `ca.py 0`, `ch.py 0 go` -> ch0.mp4, 26.4 s). Old opening Bank_Film_Opening.mp4 is retired.
- NEW ORDER of the film: 0 opening > idx 3 COOKIE JAR > 4 ZEROS > 5 > 6 > 7 > 8 > 9 > 10 > 11 LOANS > 1 THIS DECEMBER (moved late; n1 and n6 need a new line) > 12 YOUR LINE > 13. idx 2 THE OLD WAY is DROPPED (no lesson before the story). Length about 14:10. LEFT TO BUILD: 4,5,6,7,8,9,10,1,12,13 = about 12 min, 2 a day from 2 Jan (4+5, 6+7, 8+9, 10+1, 12+13), 7 Jan join + thumbnail.
- THUMBNAIL of the bank film must be the first picture of the film: masked thief, hands on the keyboard, red ENTER key, $81,000,000 on the screen.
- Render speed with the new people: about 0.5 frame/s for both workers together.

### 1 Jan 2027, 21:00 IST: bank film state
- DONE with game cast: ch0 (new opening), ch3, ch11 -> w2/ch0.mp4, ch3.mp4, ch11.mp4; preview w2/Bank_Film_New_Look_Preview.mp4 sent to user. Wait for his feedback on the look.
- NEXT: 2 Jan 14:10 run = Needle Part 3 (new cast, post 3 Jan 20:30 IST) + bank ch 4+5; then 6+7, 8+9, 10+1, 12+13; 7 Jan join + thumbnail.

## LOG 2 Jan 2027, 14:10 IST (daily run)
- 342 / 343 (Needle Part 2) still queued for 20:30 IST today. They were made before the lock (old figures). Comments: nothing new; 43529 stays (do not retry).
- NEEDLE PART 3 scheduled 3 Jan 20:30: posts 361 (IG+YT), 362 (FB), commit d23a59e. Folder w1/p3. New cast: jay (pilot, red cap, headset), capt (captain, cap, headset); set gk/film/fgr.js (uses ndl + dcx through their new X export). Facts checked again 2 Jan (AOPA 1998/2026): headings 274/270, he "four fingers", captain "two" = southwest of the jet. PARTS 4-7: reuse jay, capt, cockpit (jay(t,{..})), flight deck (cap(t,{..})), radio with real hand, window row with cast.
- COVERS for Parts 3+ are our own rendered stills (shots K, K2 in fgr.js): free, and the same people as in the film.
- NEW TOOL ear/palign.py: word times from Parakeet, works where pocketsphinx (alb.py) failed. Use `palign.align(wav, [(key,text)])` from now on, see w1/p3/al.py.
- POV HANDS: camera inside the head with cam.near .27 (S 1) or .40 (S 1.5), hand z -.50, spread -.20 closes the fingers.
- BANK FILM: idx 4 JUST ADD ZEROS = set zer.js clips ZA-ZI, idx 5 NUMBER BECOMES CASH = set csh.js clips YA-YN, cash machine atmk.js (face(t,mode), cash(u), card(u)), crew faces r1 r2 r3 in cast.js (src = base model). Both use ckj through its X export. man.js now ends every shirt at the waist (hem .115) + belt.

- 2 Jan 17:40: BANK FILM state: chapters 0, 3, 4, 5, 11 finished (w2/ch0, ch3, ch4, ch5, ch11 .mp4), ~5:35 of ~14:10. Left: 6+7 on 3 Jan, 8+9, 10+1, 12+13, join + thumbnail 7 Jan. Two chapters cost ~2.5 h render, so START the render early in the run. Preview = w2/Bank_Film_Chapters_4_5_Preview.mp4.
- Studio 2 Jan 16:53 is in PERF.md. Studio has its OWN account switcher (avatar in studio), switching on youtube.com alone is not enough; afterwards back to Hidden Ledger (done, checked). Jet thumbnail v3: not better than v2, cause unclear; look again 4 Jan.
