# Couper Ai auto-reel runbook (5 reels/day)

User's standing instruction (12 Dec 2026): every 3 hours make the next reel on the next topic from the 100-topic list and upload it to YouTube Shorts, Instagram Reels and Facebook Page Reels with cover + caption. Fully automatic, no review. Video hosting: public GitHub repo couperai/couper-reels (GitHub Pages).

SLOTS (user, 15 Dec 2026 — these SUPERSEDE the times written in the scheduled message): 5 reels/day at different Indian times to reach different groups, never all at once. Chosen from our IG data (best: lunch 12–1 PM and 3–4 PM; mornings OK; 6 PM weakest): post at 07:30 (owners before opening, school/clinic), 12:30 (lunch scroll, shopkeepers), 15:30 (afternoon lull, restaurant/hotel owners), 20:30 (evening prime), 22:00 (owners after closing). Run starts 06:50 / 11:50 / 14:50 / 19:50 / 21:20 IST; if the reel is ready early, wait (sleep) until the post time, then post. Every Sunday compare views by slot in perf.md and move the weakest slot by ±1 h (tell the user). Growth of Instagram + YouTube is Claude's responsibility (user, 13 Dec 2026): every run must try one measurable improvement.

## 0. First thing every run
- If /home/claude/.keys.env, /home/claude/reel or /home/claude/series is missing (cloud environment replaced): restore from the couper-reels repo folder ops/ (git clone couperai/couper-reels; see ops/RESTORE.md) and ask the user once for the keys .txt if keys are missing (latest upload: /mnt/user-data/uploads/*Sarvam_key.txt). Never print keys.
- Schedule the next run NOW with send_later at the next run start (06:50/11:50/14:50/19:50/21:20 Asia/Kolkata), same message, so the chain never breaks.
- Read /home/claude/auto/state.json (next_topic, next_reel, pending_post).
- If pending_post has items (e.g. upload failed last time), post them first (step 6), then continue.

## 0.5 Performance analysis (mandatory, before writing anything)
- Windsor get_data instagram (account 17841458405434095), date_preset last_28dT (trial = last 30 days only), fields: timestamp, media_id, media_caption, media_views, media_reach, media_reel_skip_rate, media_reel_avg_watch_time, media_like_count, media_comments_count, media_shares, media_saved.
- Windsor youtube (account 189204, last_28dT): video, views, engaged_views, average_view_percentage, likes, shares, subscribers_gained for posted Shorts ids (Shorts are the channel's main traffic source). Facebook reel views for posted ids when available.
- Update /home/claude/auto/perf.md: one row per posted reel and a short "Lessons" list. Pick 1-2 concrete changes for THIS reel (stronger first-second visual, length, industry, CTA, cover text, post time), write them under the reel number, and mention them in the final message.
- Baseline lessons (13 Dec 2026, 48 IG reels): best = school reels of 23 Nov (fee reminder 2,955 views, skip 30%); worst = December reels (80–190 views, skip 51–72%). Rules: frame 1 shows industry + a pain number/money in big text (no slow intro or dialogue opener); forwardable takeaway at the end; searchable first caption line; 35–45 s; schools/restaurants/hotels pull best.

## 1. Topic
- Topic list: memory file /areas/reel-topics-india.md (numbers 1-100). Use state.next_topic. After 100, tell the user and stop.

## 2. Script = spec JSON (/home/claude/series/specs/r<reel>.json, model: specs/r66.json)  — RULES (all mandatory)
- Open-loop: every line answers the previous line's question and opens a new one. No safe/flat line.
- Buyer-as-hero ("sell without selling"): the customer is the hero with a deadline/fear; the business + Couper Ai appear only as the guide.
- 7–9 scenes, total 35–45 s. Scene 0 = hook: big pain number/money + industry tag + icon visible in FRAME 1 (type coins or hook). Then problem (call/stat), turn (phone chat), how (steps), result (globe/stat), farak (compare), CTA (cta with comment KEYWORD).
- Scene types available in ReelAuto.tsx: hook, coins (3D), call, phone (WhatsApp chat), stat (counter), steps, compare, globe (3D), cta. Mix: at least 2 three.js scenes (coins/globe) per reel.
- INDIA ONLY (user, 15 Dec 2026): the page serves Indian businesses — money always in ₹ (rupaye), Indian cities/names, never $ or 'dollar', even for NRI topics (frame them for the Indian owner).
- "cap" = exactly what the voice says, Hindi in Devanagari, numbers as words, say "कूपर एआई" for AI. On-screen texts in Roman Hinglish/English; ₹ for India, $ for US.
- Illustrative names/numbers only; never fake claims about Couper Ai beyond: WhatsApp bot, AI voice agent/receptionist, CRM follow-ups, reminders, auto-updates, quotations from rate list.
- "caption" (SEO-rich, user 15 Dec): searchable first line with industry + pain + main keyword (e.g. 'Dental clinic missed calls | AI receptionist Hindi'), emojis throughout (industry + pain) + 2 lines story + "👇 Comment KEYWORD — poora setup DM karenge" + 8–10 hashtags incl #CouperAi.

## 3+4. Voice + video (one command)
- cd /home/claude/series; set -a; . /home/claude/.keys.env; set +a; python3 build.py specs/r<reel>.json Reel<reel>_<Slug>
  (one Gemini Puck take with key rotation, Sarvam fallback; cut by STT last-word alignment; whoosh + bed; Remotion ReelAuto render; mux; cover at 1.2 s; caption file) -> /home/claude/out/auto/
- MANDATORY QA before posting (user, 15 Dec 2026): python3 qa.py specs/r<reel>.json <NAME> must print PASS (₹ only, voice per scene matches, no dead air > 0.8 s, 30–50 s, cover exists, caption with emojis + 8 hashtags + Comment CTA). Never post on FAIL: fix and rebuild. Every reel and long video MUST get its cover/thumbnail set (IG cover_url, YouTube update_video_thumbnail).
- Also VERIFY: python3 -c "import voice; [print(i,' '.join(x['word'] for x in voice.stt(f'v_<NAME>/p{i}.wav'))) for i in range(N)]" — each piece must hold exactly its scene's line; if not, fix by editing the cut (delete v_<NAME>/pieces.json, adjust, rerun; the take is cached in full.wav). Look at 4–5 stills (ffmpeg -ss) for overlaps.

## 5. Host
- Copy mp4 + cover jpg (from /home/claude/out/auto) into the couper-reels clone (/home/claude/couper-reels/reels/), git add/commit/push to main.
- Public URLs: https://couperai.github.io/couper-reels/reels/<file> (wait until curl -I returns 200, up to ~3 min).

## 6. Post (Windsor.ai execute_action)
- instagram create_video_post: video_url, caption, cover_url (jpg URL), share_to_feed true, is_ai_generated true.
- facebook_organic create_reel: video_url, description = caption.
- youtube upload_video (Windsor trial may allow only 1 YouTube upload per day; on Mon/Wed/Fri the long video gets that slot, so post the Short to YouTube only on other days, choosing the day's strongest reel; if refused for a limit, skip YouTube without retrying): video_url, title (<=100 chars, ends with #Shorts), description = caption, tags, made_for_kids false, privacy_status public, category_id 22.
- On any failure: keep the reel in state.pending_post and retry next run. Never post the same reel twice (check state.posted).

## 7. Finish
- Update state.json (next_topic+1, next_reel+1, posted += {...ids/urls}).
- Send the user a short SendUserMessage: reel no, topic, links/ids, any failure.

## Gemini quota note (16 Dec 2026)
Free Gemini TTS key hits a daily 429 after ~8–10 takes (resets ~13:30 IST). Never mix voices inside one video: if Gemini fails for a part, regenerate that part later (after reset) or redo the WHOLE video with Sarvam. For reels, if Gemini is down at run time, use Sarvam for the whole reel. Ask the user for extra free Gemini keys (GEMINI2, GEMINI3…).

## Template v2 (16 Dec 2026)
ReelAuto now renders DARK by default (spec 'dark': true default in build.py) with punch-in zoom + flash on every scene cut, because the beige v1 reels had 53–66% skip vs 42% for the old 3D export reel. Compare dark v2 (Reel 68+) vs beige v1 (66–67) in the next analysis and keep the winner.

## Template v3 'story' (16 Dec 2026 evening) — DEFAULT
User pointed to the Export reel (Dg9jPtPCZc4: ~3k views, 48 comments) as the format to follow. That family (Reel3D63/65) = beige graph paper + big Hindi karaoke HEADLINE at the top (5 words at a time, current word orange), 'कहानी' / 'Couper Ai' tag, '01 · CHAPTER' mono header + @COUPERAI logo + tick progress bar, cartoon person at the bottom, UI cards and 3D globe in the middle. ReelAuto story mode (build.py default story=True, dark=False) recreates this. Dark v2 is off.
## Comment-to-lead funnel (user, 16 Dec): 24 'Export' comments -> only 2–3 forms. Rules for every reel CTA and the DM reply:
- CTA asks for intent, not a bare keyword: 'Comment EXPORT + aapka product' / 'Agar aap exporter ho to comment karo EXPORT'.
- DM reply (one message, sent within minutes): the promised value first (60-sec demo video / 1-page guide), then ONE question, then a one-tap WhatsApp link wa.me/919675547948?text=<prefilled> — no form first.

## YouTube upload rule (17 Dec 2026) — Windsor trial = 1 YouTube upload per Pacific-time day, resetting at 13:30 IST.
- Upload to YouTube only AFTER 13:30 IST. Non-long days (Tue/Thu/Sun; Sat is now a long-video day): the 15:30 slot run uploads the best recent Short (state.yt_pending or the reel with the best IG numbers) as public with a #shorts title.
- Mon/Wed/Fri: the long video gets that day's upload — the long run builds in the morning but uploads after 13:30 IST (publish_at 18:00 IST). No Short on those days.

## HIRING reels (user, 18 Dec 2026) — "Couper Ai Sales Partner", 2 per day until 31 Dec 2026
TEMPLATE: "template":"bold" (HireBold composition, style notes series/ref/erpsolver/STYLE.md; scene types hook, door, circles, cards, stairs, reveal, cta; always keep the disclaimer note). Posts at 10:00 and 18:00 IST (build runs 09:20 / 17:20, separate send_later chain "HIRING-REEL RUN"); same accounts, same QA, cover, story template; YouTube never (quota).
Offer (exact, do not exaggerate): stay in your own city; Month 1 = product details + training by Couper Ai; Month 2 = product-wise commission per sale; from Month 3 = fixed salary + fixed % commission for as long as they work with us; earnings "₹30–35k/month tak" (always "tak", never a guarantee). Requirements: educated, sales experience, comfortable meeting people; work is professional and a little technical. Deadline: 31 Dec. What they sell: Couper Ai AI Employee (WhatsApp bot, AI call receptionist, follow-ups) that saves owners' time.
CTA: Comment "JOB" + city; WhatsApp (Jarvis) +91 96755 47948; talk to AI receptionist Ankita +91 94294 91139.
Rotate angles daily (never repeat the same script): 1 earnings + structure (h1), 2 "kya aap ye 3 cheezein karte ho?" fit-check, 3 product story (owner's 3 hours saved → why it sells easily), 4 day-in-the-life of a partner (illustrative), 5 FAQ (target? leads? laptop?), 6 deadline countdown "X din baaki". Specs in series/specs/hire/hN.json; state.hire_next.
Reference style that got 509 likes / 34 comments: erpsolver "ERP बेचने और implement करने का experience है?" — question hook to the exact person, beige paper, bold Hindi text, 3 icon circles.

## TEMPLATE v4 "BOLD PAPER" = DEFAULT FOR ALL REELS (user, 18 Dec 2026 20:06: "save this style and apply in all next reels")
- Every spec sets "template":"bold" (HireBold composition). Model spec: series/specs/r74.json (topic reel) and specs/hire/h1b.json (hiring). Story v3 / ReelAuto only as fallback.
- Scene types: hook (lines + 5 icon circles), door (red sunburst, door opens on a word), circles (3 icons + dotted line + foot chip), cards (2x2), stairs (dark, climbing person), reveal (skeleton shimmer -> big number + note), call, phone (chat), stat (counter card), compare, cta (typed keyword + WhatsApp/Ankita cards + red arrow).
- Each scene: bg paper|red|dark (mix: at least 1 red + 1 dark per reel), "lines" headline = 2–4 short Hindi/Hinglish lines using k: plain/red/yellow/hl/sticker/chip; "tag" = industry · city (header right), "marquee" = 3 keywords.
- Every topic reel includes one line/chip: "Custom-coded, aapke business ke hisaab se" (user: we build custom-coded after understanding client requirement, never template products).

## DAILY = 5 topic reels + 3 extra (user, 18 Dec 2026)
Extra slots: 10:00 HIRING, 14:00 AGENCY PARTNERSHIP, 18:00 HIRING (run starts 09:20 / 13:20 / 17:20). 14:00 is 1.5 h from the 12:30/15:30 reels (no 2 h gap left in the day) — watch its views; if it hurts neighbours, move it.
HIRING copy additions: "Kamai aapki mehnat ke hisaab se: jitni takat, utni kamai, kamai ki koi upper limit nahi" (keep the honest note: fixed amount ki guarantee nahi). Also: "Hum custom-coded solutions banate hain, template product nahi bechte; client ki requirement samajh kar banate hain."
PARTNERSHIP reels (agencies ONLY: digital marketing / IT / web agencies): two options — (1) WHITE-LABEL: Couper Ai builds, agency sells under its own brand at its own pricing; (2) COMMISSION partnership: agency refers clients, gets commission per closed deal. Products: WhatsApp bot, AI call receptionist (Ankita), CRM follow-ups, custom automations — all custom-coded per client requirement. CTA: Comment "PARTNER" + agency city; WhatsApp +91 96755 47948; Ankita +91 94294 91139; call/book cal.com/couperai/30min. Specs specs/partner/pN.json; angles rotate: white-label explained, commission math (illustrative, "tak"), "aapke clients already maang rahe hain AI", we do tech you keep client, custom vs template.

## HIRING = CITY-SPECIFIC (user, 18 Dec 2026 21:03)
- Separate scripts: hiring (specs/hire/hN.json) and partnership/white-label (specs/partner/pN.json) never share a script. Daily total 8 = 5 topic + 2 hiring + 1 partnership.
- Every hiring reel names ONE city cluster from /home/claude/auto/hire_cities.json (index state.hire_city_next, +1 each hiring reel): hub city + 2-3 nearby districts, so viewers in small towns and villages feel "ye mere shehar ke liye hai".
  - Voice hook: "<Hub>, <N1>, <N2> aur aas-paas ke kasbon ke padhe-likhe logon ke liye job!" (Devanagari in cap).
  - Frame 1 headline: hub name big (k red) + "aur aas-paas" chip; header tag "HIRING · <HUB>"; marquee "<HUB> · JOB · SALES ·".
  - CTA: "Comment JOB + apna shehar/kasba".
  - Caption first line: "<Hub> Jobs | Sales Partner ₹30–35k+ ...", hashtags #<hub>jobs #<hub> #<n1> plus usual.
- If Gemini is out of quota (before 13:30 IST), use Sarvam for the WHOLE reel (never mix voices).

## TWIST EXPERIMENT — 19 & 20 Dec 2026 (user, 18 Dec 23:20) — applies to ALL 8 reels/day + long videos
Reference reels (viral, studied 18 Dec): jimhdd_fitness DgkUFAdKRPk (652K likes, 2.9K comments: viewers write "fell right into this one", "caught me off guard", "I trusted my feed" = bait-and-switch ending), olidark01 DgGnpEtxTrc (99.7K: animated miner inches from the diamond stops — twist: "you're still scrolling", calls out the viewer), what_opia Dgy7690N2OP (46.2K: Jenga metaphor "never the last block that breaks you, it's every one you pulled"), your_gym_buddy01 DhEkZcMTPK3 (145.8K, "Get up bro"), jnl.creatives DgvERtQKtkJ (12.3K, cinematic one-word captions "MOVE.", "WHEN").
Common pattern: EXPECTED setup the viewer thinks they already know -> UNEXPECTED twist that flips it -> the viewer is the character (mirror) -> one short question in caption ("What was your last 'just this once'? 👇").
Script rules (keep open-loop + buyer-as-hero; only the shape changes):
1. 0–2 s: a setup that sounds familiar/obvious (e.g. "Is clinic ki receptionist sabse mehnati hai…", "Sales job matlab dhoop mein dhakke…", "Agency ka sabse bada competitor doosri agency hai…").
2. Scenes 2–3: build that expectation with 1–2 believable details (no product yet).
3. ~55–65% mark = TWIST scene: flip it in one line ("…aur wahi har mahine ₹40K ka nuksaan kara rahi thi", "…receptionist insaan thi hi nahi", "…asli competitor aapka client hai jo khud AI seekh raha hai"). Visual: red sunburst 'door' or 'stat' scene with a sticker word (TWIST / ULTA / SACH) + punch.
4. Then the meaning: Couper Ai as guide (custom-coded, client requirement samajh kar).
5. End = mirror the viewer ("Aapki dukaan mein bhi yahi ho raha hai?") + comment keyword CTA. Caption opens with a one-line question to the viewer.
Honesty: twists must be plausible and illustrative; never fake results or fake claims about Couper Ai; hiring twist never promises guaranteed income.
Long videos (Sat professionals, Mon/Wed regular, Fri partnership): cold open with an expected->unexpected twist in the first 20 s, a second twist at mid-point, mirror question before the CTA.
EVALUATION (06:50 run on Mon 21 Dec): compare twist reels (posted 19–20 Dec) vs baseline R72–R75 on views, skip rate, avg watch time, comments, shares, saves (same slots where possible). If engagement did NOT improve (avg skip not lower AND avg watch not higher AND comments/shares not higher), switch back to the old open-loop story script (keep Bold visuals) and tell the user; if it improved, keep twist and tell the user the numbers.

## IDEA BANK (19 Dec): kishanstudio.in (verified, sells websites to shopkeepers, posts daily, label "AI content")
Reel DhFzUyDyHwT: hook = shopkeeper math puzzle "₹367 ka bill, grahak ne ₹500 diye… kitna wapas karna hai? 🤔" -> 70 comments in 21 h (people comment the answer). Pattern: a tiny puzzle/quiz from the owner's daily life in frame 1 + caption question = easy comment, then the product. Grid = tweet/screenshot-style text posts + offer creatives with WhatsApp number.
Use as a TWIST variant: 1 of the 5 topic reels/day may open with a 2-second owner puzzle ("100 enquiry, 20% reply late… kitne grahak gaye?") and ask the answer in comments; reveal answer in the reel + product. Evaluate on 21 Dec with the twist test.

## NUMBER COLOURS (user, 19 Dec 18:08) — all reels + long videos
- Profit / gain / positive result numbers (bookings badhi, calls kam hone ka fayda, ₹ kamai, 3x, +17) = GREEN (#0FA958). Loss / problem numbers (₹ nuksaan, missed calls, khaali dates, waiting) = RED.
- Use more green: every reel's RESULT stat must be green (spec "tone":"gain"); problem stats keep default red (or "tone":"loss"). Hook money-loss lines use k "red"; gain lines use k "green". Reveal (hiring earnings) is green by default.
- LongAuto: same rule for stat/coins numbers (pass tone; if the long template lacks it, add it before the next long render).

## COMPETITOR DATA (vidIQ, 19 Dec 2026) — what actually goes viral in our niche
- @wabsyin 10.8K followers/153 posts. Top: 71.4K plays + 905 comments "Launch your startup without a huge server bill — budget tech stack" (value list, comment-to-get), 20.1K ".env file exposed", 10.6K "Play account exposes address", giveaway "10K Startup Spotlight". Their Hindi business-automation reels (restaurant 50 orders, AI voice agent ₹5,000) only 1.2–1.6K.
- @shiva_kumar_promoted_services 510 followers/7 posts. Top: 41.5K plays, 528 likes, 980 comments "Restaurant QR ordering setup sirf ₹50,000" (real product demo + exact price + CTA), reposted 3 days later (3.4K/78). Medical store WhatsApp bot 3K/71 comments. (Spike with few followers may be paid boost — unconfirmed.)
- @kishanstudio.in 221 followers. Top: 13.9K/76 comments "₹367 bill, ₹500 diye…" = puzzle hook + full tour of HIS OWN app (Hisab Kitab, ₹1,000), 9.7K "advance dene se pehle 3 sawaal", founder face in profile.
- @couper_ai_in 145 followers/132 posts: last 12 reels 57–508 plays, 0–3 comments.
LESSONS: (1) show the REAL product working (screen recording) + an EXACT price; (2) one hero offer repeated many times beats a new industry every reel; (3) value/checklist reels with "comment WORD -> get it" create mass comments; (4) puzzle hook; (5) founder face/voice builds trust.

## SCULTA 3D (installed 19 Dec, user asked): open-source GPL-3 pure-Rust 3D modeling engine for AI agents (github wrong-nebula/sculta, npm sculta-3d v0.4.7 in /home/claude/sculta). Write a .sculta script -> `npx sculta eval --strict --scene --out X.glb --render X.png --view iso file.sculta` -> copy GLB to reel/public/models/ -> HireBold scene type "model3d" (model: "models/X.glb", lines, badge) shows it rotating in 3D. text3d supports only A-Z 0-9. Sample: out/auto/Sample_Sculta3D.mp4. Restore: npm i sculta-3d in /home/claude/sculta; GLB backups in ops/reel_src/public_models/.

## 19 Dec 21:27 – TOON template (user: "Sample toon best hai")
- Reel 80 (topic 82 CA March) posted early as Toon style; the 22:00 slot of 19 Dec is DONE – the 21:20 run must SKIP posting.
- Toon template: /home/claude/reel/src/auto/Toon.tsx (comp "Toon"), images in reel/public/toon, audio mix script pattern in /home/claude/toon. Props example ops/toon/toon.json.
- User rule: NO paid APIs. OpenAI images = paid, Gemini image models = limit 0 on free tier. Free-only path being built (code-drawn SVG cartoon characters). Until user approves the free version, keep Bold for scheduled reels.
- 21:40: FREE Toon sample made = Toon comp with scene "art" (street/office/twist/phone/home) drawn by code in reel/src/auto/FreeArt.tsx (Person rig: moods worry/happy/shock, talk, walk, hold phone/paper/bag). Zero API cost except Gemini TTS free. Awaiting user OK to switch daily reels to it.

## ★ LOCKED 19 Dec 21:32 – TEMPLATE v5 "TOON FREE" for ALL reels (topic 5 + hiring 2 + partner 1) ★
User: "ise lock karo next reels ke liye ToonFree… har reel me kuch na kuch improvement karte rehana."
This REPLACES Bold Paper / Iso / OpenAI images for every reel. NO paid APIs (no OpenAI images, no paid Gemini). Voice: Gemini Puck free → Sarvam fallback (whole reel).
Spec ("template":"toon"), built by build.py → comp Toon (reel/src/auto/Toon.tsx + FreeArt.tsx):
{"template":"toon","caption":"...","scenes":[
 {"art":"street|office|twist|phone|home|beach|hills|room|factory","opt":{"look":"sharma|doctor|salon|teacher|owner_woman|shopkeeper|young|hotel","sign":"SHOP NAME","cal":"31","calSub":"MARCH","stack":"files|boxes"},
  "head":"sticker headline + emoji","headTone":"yel|red|green","move":"in|out|left|right","shake":bool,
  "badge":{"t":"label","tone":"loss|gain","num":40,"suffix":"/40"}, "msgs":[{"from":"b|c","t":"..."}],
  "cap":"on-screen karaoke caption (Hinglish, digits ok)", "say":"Devanagari voice text, numbers as words"},
 ... last scene: {"art":"phone","dark":true,"cta":{"kw":"WORD","contacts":[{"l":"WhatsApp","n":"96755 47948"},{"l":"Ankita AI","n":"94294 91139"}]},"cap":..,"say":..}]}
Story = twist arc: 1 hook (street/office, problem) → 2 pain (loss badge red) → 3 TWIST (twist art, shake) → 4 solution (phone + WhatsApp msgs) → 5 result (home, gain badge green) → 6 CTA.
Hiring/partner reels use the same template: hero look "young" (sales partner) / "shopkeeper"/"owner_woman" for agency owner; city cluster name in sign/caption.
Audio bed files live in /home/claude/toon (drums.wav, bass.wav, whoosh.wav, pop.wav) – backup in ops/toon.
Rules kept: never empty frame, gain green / loss dark red, India/₹ only, QA must PASS, comment KEYWORD + shehar.

### CONTINUOUS IMPROVEMENT (mandatory every reel)
Each reel must add at least ONE concrete improvement over the previous Toon reel and log it in /home/claude/auto/toon_improvements.md
(date, reel, what changed, why, file touched). Rotate through ideas, test one at a time, keep what lifts views/comments (check perf.md):
- new art kinds (clinic, school gate, restaurant, salon chair, shop counter, hotel desk, gym, site office) in FreeArt.tsx
- more character poses/expressions (angry, crying-comic, celebrating jump), lip-sync to voice loudness, eye direction
- props per niche (stethoscope, scissors, school bag, plates), crowd variety, weather/time-of-day
- caption polish (emphasis words in green/red), emoji stickers, speed ramps, zoom punch on numbers
- SFX variety (cash register on ₹ gain, phone ring, crowd murmur), music variations (tempo per mood)
- hook tests: puzzle hook, question hook, shock number hook – compare in perf.md
Never break existing art kinds/props schema (back-compatible changes only).

## ★ 19 Dec 23:45 – POSTING TOOL: Couper Poster replaces Windsor (user: "winsar hata kar ye add karo") ★
Connector "Couperai Poster Social Automation" (tools mcp__Couperai_Poster_Social_Automation__*; skill anthropic-skills:couper-poster-autopilot).
Every run: 1) call health. 2) For each platform where health.platforms.<p>==true AND posting_enabled==true → post ONLY via schedule_post
   (video_url = GitHub Pages URL, cover_url, instagram_caption, facebook_caption, youtube_title/description/tags, type "reel", topic, niche,
   scheduled_at = exact slot ISO "+05:30"; auto_approve is on). Then list_posts/get_post to confirm status; post_stats for performance analysis (replace Windsor get_data).
3) TEMPORARY FALLBACK: if Poster says a platform is not connected or posting_enabled=false, post that platform via Windsor as before and tell the user
   in the run message which platforms still need connecting in the Poster dashboard. Remove this fallback once health shows all 3 connected + live.
Status at 23:45 19 Dec: posting_enabled=false, instagram/facebook/youtube = false (only repo connected), edition pro, auto_approve true.
Never ask for or write the cp_ key.

## ★ 21 Dec 11:00 — RELATABLE + VARIED (user: "relatability lao… same animation kyun… har video me jo bol rahe ho wo dikhao + motion graphics… log follow kam kar rahe")
SCRIPT (every reel, topic/hiring/partner):
- Scene 1 = a RELATABLE everyday moment of the owner's life, as a plain human line or "Aap bhi…?" (NEVER say or write "POV" – user: sounds like AI) (raat 11:47 bistar par WhatsApp, khana thanda / family waiting, Sunday bhi dukaan ka phone, bachche ka school function miss, chai thandi, customer ka "bhaiya bas 2 minute"). Name + city + small human detail (biwi, bachcha, chai).
- Talk TO the viewer ("aap", "aapke saath bhi hota hai na?"), not about a business.
- Every line must be SHOWN literally: pick the art kind that matches the words (night, dinner, chatfull, clock, chart, money, split, street, office, twist, phone, home, beach, hills, room, factory). Never the same fixed 5-scene order: 6–7 scenes, at least 3 different motion-graphics kinds (chatfull/clock/chart/money/split) per reel, and do not reuse yesterday's scene sequence.
- Caption ends with a relatable comment hook + "us dost ko tag karo jo yahi karta hai" (shares → follows). Keep CTA question sticker.
VISUAL VARIETY: rotate "theme" (yellow, cyan, pink, lime, orange) and "capStyle" (karaoke, box, big) every reel — never the same pair twice in a row; log the pair in toon_improvements.md.
New art opts: night{time}, chatfull{sign,chat[]}, clock{sign}, chart{bars[{l,v,tone}]}, money{dir in|out}, split{left,right}.
- 21 Dec 11:10 motion upgrade (Toon.tsx, automatic): 3 rotating scene transitions (flash / theme-colour skew wipe / circle open), headline drops in with bounce + gentle wobble, floating emoji fx (auto: loss 💸😩, gain ✨🎉💚, twist ❗⚡; or scene "fx":[...]), handheld camera drift on every scene. Keep adding one motion upgrade per day.
- 21 Dec 11:20 (user: "POV phir se bola… animation me changes nahi… follow/comment/share ke liye bhi bolo"):
  * build.py now deletes cached voice when the 'say' text changed (cache had re-used old POV audio). If you ever edit a spec's say text manually, also rm -rf v_<name>.
  * VISIBLE motion (Toon.tsx): headline SLAM (huge centre word, background dims, flies to top), story tracker chips top-right (समस्या → Twist → हल → नतीजा), radial speed lines on twist/shake scenes, hand-drawn circle drawing around badges, stronger zoom, social buttons on CTA (❤️ Like 💬 Comment 🔁 Share ➕ Follow).
  * EVERY reel CTA voice line must end with: comment KEYWORD + shehar, "us dost ko share karo jo yahi karta hai", "aise tareekon ke liye page ko follow karo". Caption too (+ "➕ FOLLOW karo @couper_ai_in").
- 21 Dec 12:25 user: "character itna mat hilao… bas thoda movement aur sync" → presenter motion toned down (talk bob 5px, scale 1%, tiny tilt, short 140px fade-slide entrance, no squash). Keep it subtle.
- 21 Dec 12:40 user OK'd the Ankit avatar sample, asked for even less movement → talk bob 2px, scale 0.4%, tilt ~1°, entrance 50px fade. Keep at this level.
## ★ 21 Dec 12:40 — ANKIT AVATAR in character videos
Use template "explain" with "presenter":"ankit" (poses in reel/public/ankit: point, happy, shock, think, phone, celebrate; backup ops/ankit) for reels where the presenter talks to camera; pick pose by expression of the line (shock = pain/hook, think = twist/question, point = explain, phone = solution/demo, celebrate = result, happy = CTA). Mode: center for hook, corner/left otherwise. Script in first person, direct to viewer ("bhai, sach batana…", "maine/humne … banaya", "main khud demo bhejunga"). Alternate templates across the day (explain-avatar / toon) so the feed doesn't look the same.

## ★★ 21 Dec 13:17 LOCK (user: "ab sare character wale reels upload karoge") ★★
ALL reels (5 topic + 2 hiring + 1 partner) = template "explain" + "presenter":"ankit" (Ankit avatar talking to camera, subtle movement only).
Keep variety inside it every reel: rotate "accent" (#FF7A1A orange, #00C2FF cyan, #FF4FA3 pink, #12B76A green, #FFC300 yellow), mix dark/light scenes, use different diagram kinds (calls, stat, flow, bars, list, big) — never the same scene sequence twice in a row; poses by expression; first-person relatable script; end with comment + share + follow. Toon template only as fallback.

## ★★ 21 Dec 17:39 user rule (Explain v2, applies to EVERY reel)
- Avatar must never be hidden: Explain.tsx v2 keeps presenter above caption+chip (bottom 235) and below the window card (window top 580, h 500). Center mode hides the chip. Check stills: face + full hoodie visible, nothing over him.
- Branding in every reel: top brand bar "CA · COUPER AI TECHNOLOGIES · couperai.in" (built into Explain.tsx).
- Last scene CTA always has a follow gift (cta.gift). Topic/partner reels: default 'Follow करो + DM "AUDIT" → FREE AI Business Audit'. Hiring: 'Follow करो → रोज़ FREE sales + AI tips'. Put the same gift line in the caption.

## ★★★ 21 Dec 22:46 user: avatar "aadha adhura" + plain Explain reels stuck at ~100 views → NEW STYLE "ToonHost"
- ALL reels (topic/hiring/partner): "template":"toon" + "presenter":"ankit" (Toon.tsx full-bleed animated cartoon scenes — the style that got ~1000 views — plus Host.tsx FULL-BODY Ankit avatar: waist-up sheet + code-drawn jeans/sneakers, ground shadow, subtle talk bob only).
- Per scene: "pose" by expression, "side" l/r alternating (captions go to the other side), short "bubble". CTA scene: host right, "gift" in cta (FREE AI Audit / for hiring: roz FREE sales + AI tips).
- Brand bar "CA · COUPER AI TECHNOLOGIES" + story tracker on top (auto with presenter). 4 rotating transitions (flash / skew wipe / circle / whip-blur), SLAM heads, speed lines, badges with count-up, emoji fx.
- Explain template is retired for posting (user said too plain).
- Sample Reel91 (topic 93 PG/hostel) = state.pending_post for 07:30 22 Dec. If user replied with changes, apply them first; if no reply, post it (it fixes what he asked) and tell him.

## ★★★★ 21 Dec 23:11 user (overrides ToonHost above): "ek character — apna ya animation wala; apna character jaisa hai waisa, kuch extra nahi; Toon animation bekar"
- ALL reels now: "template":"kinetic" + "presenter":"ankit" (src/auto/Kinetic.tsx). ONLY Ankit's avatar — no FreeArt cartoon people, no drawn legs/extras. Avatar waist-up exactly as the sheet, large, standing on the bottom edge, alternating side; subtle talk bob only.
- Top half = motion graphics: kinds words / chat (WhatsApp phone) / icons / stat (ring counter) / compare (red→green bars) / steps / cta. Side column = stacked karaoke words. Gradient palette changes every scene ("palette" offset: rotate 0..5 per reel), moving stripes, blobs, spotlight rings, particles; 3 transitions (circle from presenter / diagonal bars / flash).
- CTA: kw + Like/Comment/Share/Follow + gift (FREE AI Audit; hiring: roz FREE sales + AI tips) + question.
- Sample Reel91 (specs/r91k.json) = pending_post 07:30 22 Dec, waiting for the user's OK. If he asked for changes, apply first. If no reply by 07:30, post it and tell him.

## ★★★★ 21 Dec 23:28 user: POSTING TOOL CHANGE — from 22 Dec use Couper Poster workspace connector, NOT Windsor
- Tool: mcp__Couper_Poster_by_Couper_Ai_Technologies-6511a56b__schedule_post  (workspace ws:1 "Couper Ai Technologies" = IG couper_ai_in + FB "Couper Ai - In" 112922483752246 + YouTube "Couper Ai Technologies" UCNPITrhmKBCY7jsFwNzgoZg). Check with its my_workspace first.
  (Other workspace connectors — never use for couper_ai_in: base = Hidden Ledger ws:4, -83c33036 = Couper Ai Dukan ws:2, -9aaa84af = Front Desk ws:5.)
- It publishes at scheduled_at WITHOUT dashboard approval. Call: video_url, cover_url, caption, platforms ["instagram","facebook"] (+"youtube" with youtube_title ≤100 chars ending #Shorts, youtube_description = caption, youtube_privacy "public" only if a Short is wanted), type "reel", scheduled_at = ISO with +05:30 (the post time) — you may schedule as soon as the reel is pushed; then list_posts to confirm status and record the post id.
- Windsor only as fallback if the Poster connector errors twice; tell the user. Stats/analysis: use Poster post_stats where available, Windsor get_data still OK for reading.

## ★★★★★ 22 Dec 00:01 user: NEW 3D AVATAR PACKS (use ONLY these from now; old flat 'ankit' sheet retired)
- Green screen removed, split per pose → /home/claude/reel/public/av_<pack>/<pose>.png (backup ops/avatars). Packs:
  av_orange_full (neutral thumbs explain point shock think shrug sad angry celebrate)
  av_black_full  (same + stand)
  av_orange_half (neutral thumbs explain think shrug angry celebrate laptop phone)
  av_black_half  (neutral thumbs explain think shrug angry celebrate)
- Use as-is, nothing added. Spec: "template":"kinetic", "presenter":"av_…"; pose per scene by expression (Kinetic resolves aliases, e.g. phone→explain on full packs). Pick the pack that suits the script (laptop/phone stories → av_orange_half; hiring → full body), otherwise rotate state.presenter_rotation each reel (presenter_next). Never mix two packs or add cartoon people in one reel.

## ★ 22 Dec 00:26 user approved Kinetic + 3D avatar ("Done") — backgrounds must be WHITE + LIGHT NAVY
- Kinetic.tsx now uses only light palettes (white → light navy tints, navy/blue accents, dark navy text, green/red numbers). Do not bring back the dark gradients.
- Reel91 (light version) is approved for 07:30 22 Dec — post it as is.

## ★ 22 Dec 00:35 user: background theme = Couper AI LOGO colours (overrides the light-navy note)
- White background (very light #F2F6FA / #EEF7F7 tints), navy #143A64 text, teal #2AB2A8 highlights/accent, light grey #C9D4E0 rings like the logo border. Brand bar shows the real logo mark (public/couper_mark.png) + "COUPER AI TECHNOLOGIES". Green/red only for numbers.
- Reel91 re-rendered in this theme = the 07:30 post.

## ★★ 22 Dec 00:50 user: "kal se 8 reels isi format" (Kinetic + 3D avatar pack + logo theme) + 3 MUST rules for EVERY reel (topic, hiring, partner)
1. THUMBNAIL: every spec needs "thumb": {"pose","l1" (2–3 word hook, navy),"l2" (teal pill, may end with emoji),"badge" (red loss / green gain line),"tone","emoji"}. build.py renders KThumb → <Name>_cover.jpg; ALWAYS pass it as cover_url when posting. Check the cover image before posting (avatar not covered, text inside y 285–1635).
2. CAPTION = SEO-rich + emojis: line 1 = niche keywords + problem + "| <Service> WhatsApp Automation …" with 2–3 emojis; story lines with emojis; ✅ feature list (each line starts with an emoji); custom-coded line; question + share + follow + 🎁 FREE AI Audit + comment keyword + contacts; 12–15 hashtags (niche, city if any, #WhatsAppAutomation #AIforBusiness #BusinessAutomation #SmallBusinessIndia #CouperAi #ReelsIndia).
3. ICONS for spoken words: Kinetic shows an icon bubble for the word being spoken (auto map in Kinetic.tsx KW). Add scene "say_icons": {"word":"emoji"} for niche words the auto map misses. Each scene's graphic must show the problem visually (chat / icons / compare / steps / stat).

## 22 Dec 10:23 user: avatar cutouts must keep every detail (fingers, hands, gestures)
- Packs re-cut with ops/avatars/key2.py: no erosion/opening (that had eaten fingers), 2x Lanczos + light sharpen, soft matte + despill. Half packs drop point/shock/sad (neighbour overlap) — use full packs for those gestures. Never re-cut with the old key.py.

## ⚠️ 22 Dec lesson: ALWAYS paste the full caption text into schedule_post "caption" (never a sha256:/file placeholder). After scheduling, read back the post (list_posts) and confirm the caption starts with the real first line before the publish time; if wrong, update_post immediately (only works before it publishes).

## 22 Dec 22:25 — Hidden Ledger YouTube bug
ws:4 (Hidden Ledger) YouTube connection says UCJhrSdunVDkcpUuYfaBjU4g, but its uploads landed on Ankit's @couper_ai channel
(xIrjZTu1S1M, OngQ6qh2mWk → set PRIVATE; Ne0eVzY5HIo test already private). Do NOT post to YouTube from ws:4 until Ankit
reconnects YouTube in the poster dashboard (Hidden Ledger channel) and a private test lands on the right channel. Then re-upload
walters_r2_safe + walters_r3_banker to Hidden Ledger and delete the private copies on @couper_ai only with Ankit's yes.

## 23 Dec 01:48 — Ankit: NEW HOOK + LAYOUT RULES (apply from the 07:30 reel onward, every reel)
Problem: viewers leave in the first 3 sec. Fix:
1. HOOK = funny / totally unexpected opener that has nothing to do with business at first, then a sudden twist into the business pain.
   Examples from Ankit: "Aaj AI agents ne shaadi kar li…" → twist to his work; "Kya aapki zindagi bekar ho rahi hai?" → twist
   "…business ko kyun bekar kar rahe ho?". Before writing each hook, check what such pattern-interrupt / twist reels are trending on
   Instagram (vidIQ outlier search if credits, else WebSearch) and copy only the format, never someone's video.
   First frame must already show the hook visually (no build-up), plus a hit SFX on frame 0.
2. CHARACTER: bottom-RIGHT corner in EVERY scene (no left/right alternation), fully visible, never covered. Move captions/graphics left of it.
3. MORE animation, motion graphics and SFX: whoosh on every cut, pop on each icon/word, riser into the twist, ding/cash on numbers.

## 23 Dec 15:32 — Ankit: NEW DEFAULT TEMPLATE "desk" (Ayush explainer format) — overrides Kinetic + the "avatar bottom-right in every scene" rule
"Jo Ayush wale ke liye video banaye the usi format me agle video banao, character sirf starting me."
- spec: {"template":"desk", ...}; reference specs/r98.json; component src/auto/Desk.tsx (+ DThumb cover, made automatically from "thumb"). Font files: reel/public/fonts/anton*.woff2.
- Look: deep navy, moving stripes, Anton headings (h1 white, h2 blue), app-like panels, amber clock, swipe transitions, progress bar.
- Avatar ONLY in scene 0 (kind "hook"), never covered. No avatar in later scenes.
- Kinds: hook(h1,h2,pose,stamp,chips[{e,t}]) chat(who,msgs,ok) call(who,msgs,ok) slots(slots,taken,pick,ok) rows(rows[{e,t,s,tag,tone}],ok) pay(amt,msgs,ok) review(msgs,ok) dash(tiles,bars) hub(rows[{e,t}]) end(kw,foot). h2 max ~17 letters.
- "cap" = ROMAN Hinglish, phrases split by "|" (max ~28 letters each), same words as "say" (Devanagari). Vary the panels per topic; do not repeat the same scene order every reel.
- Keep: funny hook -> twist by ~sec 6, 30-45 s, SAMPLE label on made-up numbers, comment+share+follow+FREE audit, custom-coded line, SEO caption, QA PASS. Applies to topic, hiring AND partner reels.
- 23 Dec 20:30 slot is already filled by Reel98 (post via Poster). The 19:50 run must only chain the next run + log stats, not build another reel.
- Topics 1-100 are finished. Use /home/claude/auto/topics_next.md in order from 101.
- desk extra: kind "big"(amt,ok,note); end card props sub, extra. With shrug/wide poses use 6+ chips; chips sit behind the avatar.
- youtube_title hard limit 100 chars (schedule_post refuses longer).

## 24 Dec 06:55 — VOICE OUTAGE (read before every run)
- Free Gemini TTS = 10 requests per DAY (gemini-3.1-flash-tts), resets 13:30 IST. GEMINI_PAID = 403 "billing account has a payment or verification issue". Sarvam = 402 no credit. So no voice until 13:30 IST today unless Ankit fixes billing.
- Do NOT switch to another voice, and do not post a reel without voice. If a voice request fails: chain the next run, set state.pending_build, tell Ankit once (not again in every run), stop. Never loop retries: each try burns the daily 10.
- From 13:30: ONE request per reel, no re-takes for small things. After the evening reel, use left-over requests to voice the next morning's 07:30, 10:00 and 12:30 reels (run voice step early; build.py reuses v_<Name>/full.wav when the say text is unchanged).
- Missed slots stay missed; never post two reels together to catch up.
- UPDATE 24 Dec 11:50: GEMINI_PAID works again (Ankit fixed billing). Outage over; normal schedule. 15:30 slot is OPEN (Reel101, topic 103). Still one voice request per reel.

## ⭐ 24 Dec 12:10 — DEFAULT TEMPLATE IS "toon" AGAIN (overrides 22 Dec kinetic + 23 Dec desk for ALL reels: topic, hiring, partner)
Ankit: "engagement nahi aa raha, solution dhundho and implement karo changes". 30-day data, 112 IG reels (median views): toon 1,146 (11 reels) | bold 176 | explain 136 | kinetic 134 | desk 145.
Skip < 42% -> median ~1,170 views; skip > 50% -> ~140. Watch 13 s+ -> 1,263; < 8 s -> ~140. Gap 1.5 h did not hurt toon (1,146-1,238). Not 100% proven (toon days 19-21 Dec could also be an account-level high) -> 24-26 Dec is the test.
RULES: 1) template toon, story character only, NO avatar (one character type per reel). 2) Named person + city + concrete number and the loss on frame 0 ("Admission sirf 38"), under 12 spoken words. 3) TWIST = surprising TRUTH about the customer, scene 3, by ~10 s. No unrelated joke hooks (AI shaadi/kundli/chai got 55-61% skip). 4) One FREE useful tip scene + "SAVE kar lo" list of 3 in the caption (best reel ever had 72 saves/59 shares because it was useful). 5) CTA: easy question sticker + KEYWORD + share to a named kind of person + follow + FREE AI Audit. 6) 32-40 s. 7) Caption has the "udaharan" line for made-up numbers. 8) Vary art kinds + theme every reel (street, office, night, dinner, chatfull, clock, chart, money, split, room, factory, home, beach, hills, phone, twist); add one new art per day.
Reference specs: r101.json, partner/p6.json, hire/h12.json. cover_t 1.6 (cover = hook frame).
DECISION 27 Dec 10:15: median of toon reels 24-26 Dec. >= 500 keep; < 250 = format was not the cause -> next test fewer posts/day (ask Ankit) and tell him honestly.
Desk/Ayush format stays for long videos and client explainers.
24 Dec filled already: 14:00 Partner06, 15:30 Reel101, 18:00 Hire12. Runs 13:32/13:35/14:50/17:20 must NOT build those again: chain, log stats, prepare the next spec.

## 24 Dec 13:30 — Chat with the 2 job commenters (Ankit: "Ha bhej do and chat bhi kar lena")
People: FB "Job MANDLA mp" (comment 433, reel 1115650598156788; DM thread possibly 36903, NOT confirmed same person), IG ranjitsharma8100 "Indore" (comment 718, DM thread 40074). First reply sent 24 Dec 13:30.
In every reel run: list_comments (unreplied) + dm_messages of 40074/36903. If either of these two wrote back, answer as Couper Ai in short polite Hinglish, one message at a time, and note it in the closing reply.
Say ONLY: month 1 training; month 2 product-wise commission; month 3+ fixed salary + fixed % commission; Rs 30-35k/month tak possible, no guarantee, no upper limit; own city; needs education + sales experience, likes meeting people; apply till 31 Dec; WhatsApp 96755 47948 with name, city, experience.
Never: promise the job, fix an interview, ask for ID/bank/fees. Those questions -> "Ankit ji confirm karke batayenge" + tell Ankit. If asked whether it is a bot/person: say honestly it is Couper Ai's AI assistant.
DMs allowed only within 24 h of their last message. Other people's comments: draft and ask Ankit first.
- 24 Dec 13:31 Ankit on "training paid or unpaid?": "Free". Read as: month 1 training costs the candidate nothing AND has no salary. Say both plainly, never only "free". He also gave permission to chat in DM ("chat kar lena dm me. Permission hai") with these job people.

## ⭐⭐ 24 Dec 19:21 — NEW FORMAT "SYSTEM3D" FOR THE NEXT 7 DAYS (Ankit; sample first, WAIT for his OK before switching the daily reels)
His words: videos like instagram.com/reel/Dg7OyeqBHG7 (datacircles.lab: custom OS for a factory, before/after, "DM us OS") for the next 7 days, for EVERY business (manufacturing, service, ...): "what if we build a custom SaaS for this business / agar hum ye business chala rahe hote to aise simple manage karte", visualised in code with Three.js + motion graphics so people think "kitna easy hai"; plus some reels "agar hum ye business chala rahe hote to competition beat karke zyada client aise laate" with the system visualised. END every reel: "aapne business ke liye custom banwana hai to DM karo apne business ka naam". Make them with extra effort.
- Template "system3d" (reel/src/auto/System3D.tsx, Composition System3D, needs --gl=angle). ONE continuous 3D world, camera flies between scenes. Light white/navy/teal theme, low-poly people, HTML labels projected from 3D points. Sample spec: series/specs/s1.json (furniture). Render is slow (>8 min): run it in the background and keep the turn alive.
- Story: hook "Agar ye <business> HUM chalate?" + pain bubbles -> 3 scattered tools -> ONE system -> step 1 live flow -> step 2 one tap + WhatsApp to customer -> step 3 alert before a problem -> owner 1 screen + chai -> DM APNE BUSINESS KA NAAM.
- Never copy the reference's client, screens, logo or text. Numbers = demo data, say so.
- Every business needs its OWN 3D world/props (not a recoloured furniture factory).
- 24 Dec 19:51 Ankit sent the 8-point list (procedural modelling, PBR materials, instancing, shadow mapping, water shader, emissive lighting, particle systems, bloom + colour grading) and wants ALL in these videos. System3D.tsx v2 has all 8 (Inst, Water, Burst/Dust, Post = bloom + Grade, RoomEnvironment PBR). STORY LIGHT: dusk (day=0) in hook/problem, turns to daylight in the "build" scene when the system connects (confetti). Keep this in every System3D reel; do not raise day lights/bloom (washes out).
- 24 Dec 20:34 Ankit: "Ye samudra ke beech me q kar de factory" -> NO sea/water ground. Setting must be the REAL place of that business (industrial area: land, road, trees, factory building, street lights, neighbours; clinic = market street, etc.). Techniques only where they make sense (water shader only for liquids).

## ⭐⭐⭐ 24 Dec 21:10 — DEFAULT FOR THIS CHAT (overrides toon + earlier SYSTEM3D notes). Ankit: "Ok isko thoda better karna ... use this as default"
- Every reel of this chat = "law-3d-reels" skill look (copy in /home/claude/law3d_ref; textured clay 3D, new shot every 1-3 s), applied to our business topics. 7 points: MATERIAL real textures with cracks/stains/wear; LIGHT clear sun, soft shadow, sky reflection, dust, far blur; PLACE every shot full (boards, wires, fan, pots, chairs, files, vehicles, shops, trees); PEOPLE right proportions, fingers, hair, cloth folds, blink, lips, each different; MOVEMENT natural, background people busy; CAMERA cut every 1-3 s, near+far, background blur; SOUND of the place (bazaar, steps, paper, stamp).
- Only code/free tools (three.js, Blender via pip bpy 5.3.1 available). No AI video. New set + new angles each reel. What is spoken is on screen. Hinglish captions.
- GATE: script first -> 6 test photos -> render ONLY after he writes "ab edit karo". No fully automatic render/post in this format. Fix anything fake/empty before showing.
- So scheduled runs (06:50/11:50/..., partner, hiring, long) must NOT build or post toon/desk/system3d reels by themselves: chain, log stats, and prepare script + 6 stills for his OK (one at a time, never a pile of questions). If he answers that toon should fill the other slots, follow that.
- The skill has known limits (no fingers, simple faces): his points 4 need new people models. Improve those first.
- 2 LONG VIDEOS in this 3D style, uploaded to @couper_ai; thumbnail from REAL photos (licensed free: Wikimedia/Pexels/Unsplash type, no public figures), must look real. Topics: ask him (asked 24 Dec 21:15).
- A/B/C question (avatar or not): not answered in words; skill rule = no avatar mixed with 3D people.

## 24 Dec 21:41 — LONG VIDEOS = OWNER'S STRUGGLE STORY, NOT SELLING (Ankit, every long video)
"isme aisa nahi lagna chahiye ke hum kuch selling kar rahe hai, sirf ek business owner ka struggle dikhana hai har long me, aur last me apna solution, but branding full video me rahegi."
- ~85% = one named (fictional) owner's human story; no Couper pitch, features, phone numbers or CTA in it. Solution only in the last ~30-40 s, told as what the owner changed. Branding = small Couper Ai logo in a corner for the whole video + natural set props. End line "kahani kalpanik hai". No invented results/clients.
- Topics OK'd ("ye theek hai"): 1 furniture factory, 2 clinic night call. Script 1 in series/long/scripts/S1_ramesh_furniture.txt. Next step: his OK on the script -> 6 stills -> "ab edit karo".
- His "ye theek hai" also taken as yes to: cartoon (toon) reels keep running automatically in the daily slots (topic/hiring/partner) until 3D reels are approved. Told him so 24 Dec 21:45; if he objects, stop. Fri 25 Dec 11:30 long run: do NOT build an old-style long video; work on this one instead.

## 24 Dec 22:05 — COUNT + SCRIPT 1 APPROVED (Ankit: "script ok. 2 long video per week and with great real looking thumbnail that drives ctr and 5 reels per day.")
- 5 reels/day TOTAL (was 8): 07:30 topic, 10:00 hiring (till 31 Dec), 14:00 partner, 18:00 topic, 20:30 topic. No 12:30/15:30/22:00 any more. Told him this split.
- 2 long videos/week (was Mon/Wed/Fri/Sat). Publish 18:00 IST after his approval.
- S1 script approved. Next: 6 stills + thumbnail draft.
- 3D people: MakeHuman CC0 (github makehumancommunity/makehuman) via Blender bpy (cp313 wheel). Real photos: upload.wikimedia.org is reachable from the shell; pexels/polyhaven are not.
- The stored prompts of "Hiring reel run 10:00" and the Fri 25 Dec 11:30 long run could not be changed (need approval on his PC) and still show the old text: when they fire, THIS section wins (hiring once a day at 10:00 -> chain to next day 09:20; Friday -> continue S1, no old-style video).

## 24 Dec 23:00 – STORY3D engine (long S1 "Sofa Kahan Hai?")
- Folder /home/claude/story3d (backup couper-reels/ops/story3d). three.js only, NO Blender (user 22:21), no AI video. People = makehuman-threejs (CC0) in people.js, cast.js; sets in sets.js; look in film.js (PCSS, GTAO, bloom, DOF, shafts); shots: edit shots.py -> python3 shots.py -> node shoot.mjs s1 <shot>.
- Reference reel DhTTVs1ESYv (promptroad, 11 techniques one by one). User wants render time LOW.
- Measured 24 Dec: full frame 6-7 s; with o.rect (scissor around moving people) + no shadow update 2.0-2.5 s. Plan: static plate per shot, people at 12 fps, camera push done 2D in post => approx 3 h for 4.5 min.
- Stills sent 24 Dec ~23:00. Render ONLY after "ab edit karo". Thumbnail with real photo still pending (Wikimedia 429; candidate CC BY 2.0 "Carpentry workshop full of machines and wood" by Shixart1985; retry once later, one request).
- Credits for description: SheenWoodLeatherSofa + GlamVelvetSofa (Khronos glTF Sample Assets, CC BY 4.0; read LICENSE.md for author names), MakeHuman CC0.
- 25 Dec 11:30 run: no old long video; if no "ab edit karo" yet, only do thumbnail + animation prep.

## 25 Dec 01:35 – S1 DONE
- "Sofa Kahan Hai?" 3:27 rendered after "ab edit karo" (24 Dec 22:46). Poster ws:1 long post scheduled 25 Dec 18:30 IST. Check at 19:00: published? title/description/tags/thumbnail present? chapters?
- 25 Dec 11:30 long run: S1 is finished, DO NOT remake. Use it for long 2 (clinic/doctor night-call struggle story): SCRIPT FIRST, show him, wait.
- Pipeline (story3d): vo/script.txt -> vo/gen.py (3 parts, Puck) -> tr.py -> vo/cap.py -> shots_v.js/v_part.js -> python3 mkv.py -> node rv.mjs t <shot> (still) -> ./runall.sh in background (~1h45 for 3:27) -> snd_v.py -> concat l.txt. Movers outside the people bbox need `ext:` points or full:1, or they leave a ghost.
- Thumbnail: 3D frame used because Wikimedia kept returning 429; swap if Ankit sends a real photo.

## 25 Dec 02:00 – CHARACTER STYLE CHANGE (Ankit 01:37) – applies to all next 3D reels + long videos of this chat
- S1 stays as it is. From now: characters CARTOONISH (big head, big eyes, thick brows/moustache, smooth painted skin, chunky hands) but premium finish. Realistic MakeHuman people are out. Cast entries `tr`, `ts` in story3d/cast.js (toon:{head,eye,hand}, brows, skin tex t_*.jpg) = the approved direction; make beti/karigar etc the same way.
- FINGERS: grip() bent the wrong way in S1; sign fixed in people.js. Before any render run `node shoot.mjs hd relax-f half-f fist-f point-f relax-b fist-b point-d` and look.
- Finish checklist from reel DhQPyrSBIjr: bevel+subdivision (RoundedBox, no sharp blocks), procedural modeling, PBR, glass transmission, emissive, soft shadows, particles, depth of field, bloom + color grading.
- Thumbnails must stop the scroll: two faces in conflict, one object that tells the story, 2-3 word text, readable at 246 px wide (th2 + th.py).

## 25 Dec 07:00 – voice quota
- GEMINI_PAID prepaid credit is finished (HTTP 402). Free key: 3.1-flash-tts hits its 10/day limit.
- voice.py now falls back to gemini-2.5-flash-preview-tts on the free key (same Puck voice, own daily limit). One take per reel; don't waste calls on tests.
- If both are used up, Sarvam is the fallback for the WHOLE reel (never mix voices). Do not add billing; Ankit was told on 25 Dec 07:00.

## 25 Dec 09:30
- voice.py cutter: when the STT word time misses a pause, it now snaps to the nearest real pause (it had cut "Bho|pal"). Still transcribe every piece p0..pN after a build.
- New art kinds: salon (dir out/in), cv (left = count). night: opt.left "quiet" shows "0 jawab" instead of "+14 msg". street: opt.dir "open" = happy owner.
- Hiring captions/voice must say plainly: month 1 free training, NO salary that month. Ref spec: specs/hire/h13.json.

## 25 Dec 11:30 – LONG 2 = S2 "43 Message" (Dr. Anjali)
- Script series/long/scripts/S2_doctor_anjali.txt sent to Ankit; wait for OK, then 6 stills (cartoon people, hands tested), then "ab edit karo". Long runs now Mon/Thu 11:30 (2 a week).
- Medical safety: system never diagnoses; emergency = call / 108 / 112; keep the end line. VO file in Devanagari is made at voice time.

## 25 Dec 13:50
- Toon.tsx pan fixed (left/right moves showed a thin black strip at the side). After every build also run `python3 /home/claude/series/edges.py <mp4>` -> must say EDGES OK.
- raw.githubusercontent.com caches a file for minutes: after a fix, publish under a NEW name (_v2), never overwrite before scheduling.
- FREE tip scene: always add msgs with the list, so there is something to save.

## 25 Dec 17:30
- Toon.tsx: circle transition had one full BLACK frame in every toon reel; background is now the theme colour. edges.py now checks every frame -> must be EDGES OK.
- night art: sleeper now looks like the owner; use opt.dir "sleep" when he is asleep (phone buzzes on the table, no second copy of him). New art: flats (dir out = KHAALI night, in = SOLD day).

## 25 Dec 20:00
- clock art: opt.time makes the hands stop on that time. New art: jewel (dir out = message storm, in = bride happy).
- S1 long video is live: cSn6B-Be15E (post 83).

## 26 Dec 07:00 – HOOK PATTERN (wins: 102, 103, 105; 27–32% skip)
Frame 0 = one calm wide picture of EMPTY things (rooms, flats, seats) at night, owner small and clear. Line 1 = exact night time + one customer asks + "subah tak doosre ke paas". Then rupee loss, twist = "use bas X chahiye tha". No clutter moving over the face. Use it for topic, partner and hiring reels where it fits, but change the setting and the X each time.
Do NOT move slots on the "night is better" idea: 106 at 20:30 got only 153. New art: bus (dir out/in, sign).

## 26 Dec 09:35 – voice backup status
- Checked today: SARVAM and OPENAI accounts have NO credits, GEMINI_PAID empty (25 Dec). So the ONLY voice is the free Gemini Puck (3.1 ~10/day, then 2.5 with its own limit). If both are out: do not post a silent or mixed-voice reel; keep the slot for later the same day (limit resets 13:30 IST) and tell Ankit.
- STT rounds "साढ़े तीन हज़ार" to 3,000 on long audio; check such numbers on the slowed last 2 s of the piece. New art: station (sign, time). Hire15: city idx 13.

## 26 Dec 13:50
- "HTTP 402" after a build is usually NOT the voice: Gemini worked, the scene cut failed and the Sarvam fallback has no credits. voice.py now stops with CUT_FAILED; then list silences, write v_<Name>/cuts.json (n-1 times, always inside real silence) and rebuild. full.wav is reused, no new voice call.
- LOOKS: teacher = woman. Check that the character fits the name (Rohit, Neha...). New art: desks (out = KHAALI, in = DEMO).
- After a failed build delete /tmp preview files, old pictures can be shown by mistake.

## 26 Dec 17:27
- Hook pattern confirmed twice (105, 107: 1,250 views each). New art: lab (out = KHAALI tubes, in = filled; time). Vary the twist: 108 = 'kaam ho chuka tha, bas batana reh gaya'.

## 26 Dec 19:57
- In new arts put the owner at y ~1660 (not 1880) so his face stays ABOVE the caption line (y ~1390). New look: mechanic. New art: garage (out = 3 KHAALI bays, in = 3 cars; sign).
- 109 tests a one-word question (HAAN / NAHI).

## 26 Dec 21:00 – NEW PLAN (Ankit 20:27: "video bhale he kam banao lekin engagement aana cahiye ... log jaise kar rahe hai waise karo, ek cheez pakad ke mat baitho"). OVERRIDES the 5-a-day plan and the 26 Dec hook-pattern rule.
- ONE strong reel a day at 18:00 IST (IG + FB + YT). Daily hiring and partner reels are PAUSED (tasks disabled, not deleted).
- Judge by shares + saves + comments, not views. Review after 7 reels (3 Jan).
- Evidence: own Export reel (15 Dec) 2,972 views, 47 comments, 54 shares, 67 saves, 20.4 s. Competitor @busiman_official: "Website banwane ka paisa dene se pehle ye 4 sawaal" 2,388 likes + 464 comments in 23 h; the same page's story reel 25 likes, stat reel 51, WhatsApp-message reel 67 likes + 51 comments. (Paid boost cannot be ruled out.) Our "customer chala gaya, raat 9:52" stories: up to 1,250 views, ~0 shares, 0 comments.
- Three formats, rotate, never the same format two days running: (A) paisa bachao checklist = useful even if they never buy from us; (B) funny owner skit about something the VIEWER himself does; (C) sawaal/debate with two easy answers.
- No pitch, no phone numbers, no keyword + shahar in A/B/C. End = "is dost ko bhejo" + one easy question with 2 tap-size answers + follow. Couper Ai branding stays on screen.
- One in 7 may be a direct offer reel (Export pattern: foreign buyer + time pressure + 3 badlaav + keyword).
- Built: r110 (format A). New art: weblock (dir out/off/in), checklist (rows, n, dir in). cta.send + cta.opts = share card. spec "stages" = top chips. First headline now fits on frame 0. Never show a real-looking domain on screen.
- edges.py prints false hits on dark navy checklist frames: look at the frame, ignore if no strip.
- Next topics: B 111 "Owner jo khud kehta hai 'kal se pakka'..."; C 112 "Udhaar dena chahiye? HAAN / NAHI"; A 113 "Software lene se pehle 5 chhupe kharche"; A 114 "Social media agency ko paisa dene se pehle"; A 115 "Fake payment screenshot pehchano".

## 26 Dec 21:10 – 3 REELS A DAY + STYLE ROTATION (Ankit 20:45: "kam se kam 3 karo, 1 partner, other jo tumne bataye, animation skills add karo jisse story sahi se samjha sako, baar baar ek hi animation code nahi"). Overrides "1 a day" of 21:00; the rest of that section stays.
- Slots IST: 14:00 partner (IG+FB), 18:00 and 20:30 = two of the formats A checklist / B funny skit / C sawaal-debate (IG+FB+YT). Run at 14:30 builds the NEXT day's three.
- Never the same animation style twice in a row. Log every reel in /home/claude/auto/style_log.json in posting order; qa.py fails on a repeat. Spec field "style".
- Styles: "doodle" (Doodle.tsx, rough.js: one sheet, one pencil, camera travels station to station, last scene zooms out to the whole map; uke.wav + scratch) for choices, steps, comparisons, how-it-works. "kathputli" (Kathputli.tsx: puppet stage, curtain, hanging cards, stamp ×n, calendar; folk.wav) for funny skits. "checklist" (Toon + weblock/checklist art) for paisa-bachao lists. "toon-story" old look, at most twice a week. 3D (law-3d / object-story) only with script -> stills -> "ab edit karo".
- Pick the style by the story, not by turn only. Add ONE new style or a big new set/prop every few days (ideas: akhbaar/newspaper cut-out, phone-screen drama, board-game path, paper-craft city, split-screen race). New puppets, backdrops and doodle icons for every reel.
- Partner reels: useful first (choices, what to get in writing), Couper Ai one line near the end, easy 1/2/3 question. Agencies only.
- Doodle: els are drawn one after another automatically in the first 68% of a scene; keep 4-8 els, put main person first. Kathputli: puppet s<=0.86 when a card hangs, calendar s 0.7.
