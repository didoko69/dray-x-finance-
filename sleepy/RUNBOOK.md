# Sleepy History Hour — daily run (scheduled task reads this)
Channel: Sleepy History Hour (@sleepyhistoryhour-k2u), id UC23z56P0FsacPUIvA8vBKDA, Google account didoko609@gmail.com.
Owner: Daniel (handed full control to Claude; goal = monetization: 1,000 subs + 4,000 watch hours). He does not review before posting.
Format: calm "history for sleep" long-form. Narrator bm_george (Kokoro, en-gb, speed 0.86), slow painted night scenes (scenes.py),
soft rain + drone bed, chapter cards. 55–70 min per video, 3 videos a week (Mon/Wed/Fri). Upgraded 2026-12-15 after research — see STRATEGY below. Repo folder: /home/claude/dray-x-finance-/sleepy (the Dray x finance channel itself is PAUSED — never upload there).

## Steps
1. Setup (repo root /home/claude/dray-x-finance-): `bash tools/setup.sh` (kokoro models) and
   `pip install --break-system-packages -q cairocffi opencv-python-headless`.
2. Topic: if sleepy/plans/ has a plan whose slug is not in sleepy/EPISODES.md, take the lowest-numbered file (it has the chapter list and maybe matching images in sleepy/episodes/<slug>/images/ch<N>_<k>.jpg, and maybe Daniel's thumbnail sleepy/episodes/<slug>/thumbnail.jpg). Use its chapters IN THAT ORDER so the images match. Otherwise: first line of sleepy/TOPICS.md not in EPISODES.md, and give every chapter a rich, varied scene spec (sky, layers, moon/stars/fog) so build.py draws the visuals itself. Daniel decided (Dec 15) that videos are made fully by Claude — no Flow/Gemini image step.
3. RESEARCH (required): WebSearch/WebFetch 3+ reputable sources (encyclopedias, museums, universities, major history sites).
   Save sleepy/episodes/<slug>/sources.md. Only state things the sources support; say "historians think" / "probably" for uncertain parts.
4. SCRIPT: write sleepy/episodes/<slug>/script.json (see build.py docstring). Rules (STYLE below). 6,500–8,500 words in 8–12 chapters (≈55–70 min).
   Each chapter has a "scene" spec using the layer names in scenes.py that fit the place (e.g. Egypt: dusk + pyramids + palms; Vikings: night + mountains + sea + ship + snow).
   "thumb": 2 lines, line 1 = 2–4 words (the place/era), line 2 = short calm hook ("fall asleep in 1350"). title_full = the YouTube title (see TITLES).
5. BUILD: `python3 sleepy/build.py sleepy/episodes/<slug>` (TTS ~35–45 min — run it in the background and poll). Must print DONE with 50–75 min and < 90 MB.
   Look at 4 frames (ffmpeg -ss … -frames:v 1) and the thumbnail before uploading.
6. HOST: orphan branch `media-sleepy` of didoko69/dray-x-finance- (replace each run):
   rm -rf /home/claude/media && mkdir /home/claude/media && cd /home/claude/media && git init -q -b media-sleepy
   cp <ep>/out/video.mp4 <ep>/out/thumbnail.jpg . && git add -A && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "media <slug>"
   git remote add origin https://github.com/didoko69/dray-x-finance- && git push -q -f origin media-sleepy
   Check https://raw.githubusercontent.com/didoko69/dray-x-finance-/media-sleepy/video.mp4 returns 200.
7. UPLOAD with Zapier YouTube upload_video using ONLY connection 0289dfcb-e7e0-8879-8131-8c90d6ed5f0c (Sleepy History Hour).
   Never the other YouTube connections (Divine 0215c091…, Dray 02809199…, Splendid 026a2672…). Params: title, description (package.json), tags,
   video URL, thumbnail URL, privacy_status public, category_id 27, made_for_kids false, default_language en, notify_subscribers true.
   Verify the response channelId == UC23z56P0FsacPUIvA8vBKDA. If the thumbnail failed, try upload_video_thumbnail once. After any error, check the
   channel's videos (find_video channel_id, order date) before retrying — never upload twice. If YouTube rejects the length (channel not verified),
   email Daniel: "Please verify the channel at youtube.com/verify (signed in as didoko609@gmail.com)".
7b. SHORT: cut one 45–58 s vertical Short from the most interesting calm moment (a surprising everyday fact). ffmpeg: blurred 720x1280 background + the 16:9 frame centred + a 3–6 word question on top (Bebas Neue, gold). Title "<curious question> #shorts", description "Full sleep story: https://www.youtube.com/watch?v=<id>". Upload with the same connection (public, category 27). Host it on media-sleepy too (second force-push).
8. Log: append `date | slug | title | video id | minutes` to sleepy/EPISODES.md, commit + push main.
9. Email Daniel via Zapier Gmail (didoko289@gmail.com): subject "✅ Sleepy History Hour: <title>", body = link + length. SendUserMessage the same.
   On failure: no upload, subject "⚠️ Sleepy History Hour failed" + reason.

## STYLE (what makes sleep history work)
- Second person, present tense, slow and gentle: "You wake before dawn in a small stone cottage. The fire has burned low."
- A full day or season in a real place and time, told through ordinary life: food, work, clothes, smells, sounds, beliefs, small worries.
- Calm, sensory, a little dry humour, NO cliffhangers, no shocks, no violence detail, no "subscribe" lines in the narration.
- Real facts woven in gently ("A loaf of bread might cost …" only if sourced). Long flowing sentences mixed with short ones.
- Start: a soft 3–4 sentence welcome ("Hey, welcome to Sleepy History Hour. Get comfortable, dim the lights… tonight we travel to …"). End: fade out gently, no outro.
- Every video must be new research and new writing — never reuse paragraphs (YouTube demonetizes repetitive mass-produced content).

## TITLES
"<Place / era> | Fall Asleep to <the life of …>" e.g. "A Night in a Medieval Village | Boring History for Sleep",
"Life as a Viking in Winter | Calm History to Fall Asleep To". ≤ 75 chars. Tags: history for sleep, boring history for sleep, sleep story,
bedtime history, calm narration, fall asleep fast, <era>, <place>, ancient history, medieval history, relaxing history.

## STRATEGY (research 2026-12-15 — read before every run)
- YouTube Partner Program from 2027-02-01: 1,000 subs + 8,000 watch hours/365 days. Long, calm videos that people play to sleep are the route.
- Danger: YouTube's inauthentic-content policy demonetized long sleep compilations with static/AI visuals that look interchangeable (Sept 2026),
  and channels with synthetic narration + templated thumbnails + inhuman upload pace (Jan 2026). So EVERY video must be clearly its own work:
  fresh research and script, its own scenes (drawn by scenes.py from each chapter's scene spec; use images/ only if they already exist — never wait for or request external images), its own thumbnail, distinct title — never a template swap.
- Few, high-effort videos beat volume: 3 per week, well researched, strong calm opening, consistent look.
