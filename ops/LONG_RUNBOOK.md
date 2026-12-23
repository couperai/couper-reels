# Couper Ai long YouTube video runbook (3 per week)

User's standing instruction (12 Dec 2026, 21:22 IST): from Monday 14 Dec 2026, at least 3 long YouTube videos every week on the topics people are actually searching/asking (YouTube search, Reddit, Quora, forums, Google "People also ask"), each with an eye-catching click-worthy thumbnail, SEO title, emoji-rich SEO description, tags, chapters, published at the best time.

## Schedule
- WEEKLY MIX (user, 18 Dec 2026 21:09): 4 long videos/week —
  - Mon + Wed: REGULAR (searched business-automation topics for Indian owners, as before).
  - Fri: AGENCY PARTNERSHIP / WHITE-LABEL (only for digital-marketing / IT / web agencies: white-label under their own brand + pricing, or commission partnership; Couper Ai builds custom-coded solutions per client requirement, never template products; CTA comment PARTNER, WhatsApp +91 96755 47948, Ankita +91 94294 91139, cal.com/couperai/30min).
  - Sat: PROFESSIONALS (people who want to switch jobs, start professional work or a side hustle: become a Couper Ai sales partner from their own city — month 1 training, month 2 product-wise commission, month 3+ fixed salary + fixed % commission; "income ki koi upper limit nahi, jitni mehnat utni kamai" with the honest line "fixed amount ki guarantee nahi"; must be educated, sales experience, comfortable meeting people; work is professional + little technical; CTA comment JOB + city, WhatsApp, Ankita). Topics from what professionals search: side hustle India, job switch after 30, sales career, AI jobs without coding, earn from home town.
  - Use the Bold Paper look (TEMPLATE v4 in RUNBOOK.md) for long videos too once LongAuto supports it; until then LongAuto.
  - On Mon/Wed/Fri/Sat the long video takes that day's single YouTube upload (no Short that day).
- Mon, Wed, Fri, Sat. Run starts 11:30 IST (after the 11:00 reel). Upload as private with publish_at = same day 18:00 IST (YouTube scheduled publish; Indian evening peak 7–10 PM).
- First thing: schedule the next long run with send_later at the next Mon/Wed/Fri/Sat 11:30 Asia/Kolkata, same message.
- Gemini voice: rotate keys (gem_voice.py does it). If all keys are out, use Sarvam (Shubh narrator) rather than skipping the video.

## 0.5 Analytics before every new long video (mandatory, user's instruction 13 Dec 2026)
- Windsor youtube (account 189204), last_28dT: (a) per long video: video, views, average_view_duration, average_view_percentage, likes, comments, shares, subscribers_gained; (b) traffic_source + views + estimated_minutes_watched, traffic_source_detail for YT_SEARCH terms; (c) retention of the latest long video: elapsed_video_time_ratio, audience_watch_ratio, relative_retention_performance (filter video eq id); (d) comments (comment_video_id, comment_text) -> topic ideas.
- If signed in to YouTube Studio in the cloud browser, also read impressions + CTR per video.
- Update /home/claude/auto/long_perf.md; decide 2–3 concrete changes and write them there before scripting; mention them to the user. Swap a thumbnail if a video has < 20 views after 3 days.

## 1. Topic research (15 min, real searches, no guessing)
- WebSearch (standard) several angles: "<industry> owner question AI WhatsApp India", "reddit small business India AI receptionist", "quora how to get more customers <industry> India", "how to automate WhatsApp for business Hindi", YouTube autocomplete-style phrasings ("AI se business kaise badhaye", "WhatsApp automation kaise kare", "missed calls customers lose", "Google reviews kaise badhaye" etc).
- Pick ONE question that: many people ask, ties to a Couper Ai service, and has not been covered (check /home/claude/auto/long_state.json `done`). Prefer industries that performed best in /home/claude/auto/perf.md (schools, restaurants, hotels).
- Record: question, sources (URLs), target keyword + 5 secondary keywords.

## 2. Script (5–8 min, 6–8 parts, lines.py R[300+k])
- Hook in first 10 s answering "why watch" with a number/pain; open-loop rule (every line answers one, opens one); buyer/customer-as-hero examples; practical step-by-step value (people must be able to act on it); honest limits; Couper Ai only as guide + CTA (comment keyword, +91 82184 77767).
- Numbers illustrative and labelled; facts from research cited in description.

## 3. Production
- NOTE (15 Dec 2026): the old long pipeline (src/long/LongAS.tsx, long_cut2.py) was lost in an environment reset. Build the long video with /home/claude/series/build.py logic and a 1920x1080 landscape variant of ReelAuto (add a LongAuto composition: same scene types laid out for 16:9, chapters as header, karaoke captions). Save it into couper-reels/ops/ when made. (reuse long pipeline)
- gem_voice.py per part → STT → auto_cut.py/long_cut2.py + check.py → timeline.py → mix.py → concat mix.
- Visuals: 1920x1080 Remotion comp modelled on src/long/LongAS.tsx (Anton/Poppins fonts, cards, UI mockups) + some three.js scenes (Reel64 Globe/Clock3D etc.) and Gemini/Pollinations background images when available. Check stills, render (concurrency 2), mux.
- Thumbnail (user approved 13 Dec 2026): OpenAI gpt-image-2 via thumbs/oa/gen.py (ops/thumb_gen.py in repo): realistic Indian business owner with strong shocked/worried face + eye contact, phone/UI showing the pain number, ₹ amount, 3–5 word glossy 3D Hinglish text, red/yellow/white on dark (reference: Meta Ads 'LEADS GALAT SHEHAR SE?!' thumbnail). size 1536x1024 -> crop (0,10,1536,874) (top-aligned; text usually sits at the top) -> 1280x720, view it, JPEG < 2 MB. If OpenAI fails, PIL fallback. Never print the OPENAI key.

## 4. Upload
- Push mp4 + thumbnail jpg to couperai/couper-reels/long/ (GitHub Pages URL https://couperai.github.io/couper-reels/long/<file>). Video must be < 100 MB (re-encode crf 24 if needed).
- Windsor youtube upload_video (account 189204): title ≤ 70 chars with main keyword first + emoji, description (first 2 lines = keyword-rich hook, emojis, chapters with timestamps, CTA/contacts, sources, "illustrative numbers / AI voice" note, 3 hashtags), tags (15), category 22 or 27, made_for_kids false, privacy_status private, publish_at <day>T18:00:00+05:30.
- Then update_video_thumbnail with the jpg URL (works only if the channel is verified; if refused, tell the user once).
- Update long_state.json (done topics, video ids) and send the user a short SendUserMessage: title, link, publish time, topic source.

## Upload timing (17 Dec 2026): Windsor allows 1 YouTube upload per Pacific day (resets 13:30 IST). Build in the morning, but call upload_video only after 13:30 IST, publish_at 18:00 IST.

## Daily long-video thumbnail/title check (user, 17 Dec 2026 — change WITHOUT asking)
Runs every day at 10:15 IST (self-chained send_later). For every long video in long_state.json younger than 30 days:
1. Windsor youtube get_data (account 189204, last_28dT): video, views, average_view_percentage. Impressions/CTR are NOT in the API; if the cloud browser is signed in to YouTube Studio, read impressions + CTR per video there. Otherwise use views gained in the last 24 h as the proxy.
2. Low = CTR below the channel average (Studio) OR, without Studio, < 10 views in its first 48 h / < 3 views in the last 24 h after that.
3. If low and the last swap was > 48 h ago: make a new FREE thumbnail with /home/claude/thumbs/free/mk.py (code-drawn Toon still + bold text; NO OpenAI – user forbids paid APIs) and a new title, inspired by top Indian Hindi business/tech YouTubers' patterns (one strong emotion face, 2–4 word outcome/curiosity text, ₹ number, title and thumbnail say different things, keyword early in title). Push the jpg to couper-reels/thumbs/, update_video_thumbnail + update_video_details (title). Log in long_perf.md (date, old→new, numbers) and tell the user in 2 lines.
4. Max 1 swap per video per 48 h; keep a version history in long_state.json.


## TWIST (user 18 Dec 23:20): every long video from 19 Dec follows the TWIST rules in RUNBOOK.md (expected -> unexpected cold open in first 20 s, second twist at mid-point, mirror question before CTA). Evaluate with the reels on 21 Dec.

## 23 Dec: upload fallback
If Windsor upload_video says the 1/day limit is used, schedule the long video via Couper Poster ws:1 schedule_post (type "long", platforms ["youtube"], scheduled_at 18:00 IST, youtube_title/description/tags/thumbnail_url, privacy public). Poster publishes at that time (no Windsor quota needed).

## 23 Dec 14:36 — Ankit: THUMBNAIL STYLE LOCK (long videos)
Only two styles: (A) full AI photorealistic real-looking people/scene, or (B) white logo theme + his 3D avatar (ops/mk2.py). NO flat cartoon / yellow toon thumbnails.
Free Gemini key has no image quota (429 on every image model, 23 Dec), so default = B. Do not spend the paid key on images unless Ankit says yes.
No invented results as fact ("100% fees aayi") in thumbnails or titles.
