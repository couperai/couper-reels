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
Used topics: crosswalk button, elevator button, fake thermostat, illusion of control
