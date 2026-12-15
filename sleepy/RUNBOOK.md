# Sleepy History Hour — daily run (scheduled task reads this)
Channel: Sleepy History Hour (@sleepyhistoryhour-k2u), id UC23z56P0FsacPUIvA8vBKDA, Google account didoko609@gmail.com.
Owner: Daniel (handed full control to Claude; goal = monetization: 1,000 subs + 4,000 watch hours). He does not review before posting.
Format: calm "history for sleep" long-form. Narrator bm_george (Kokoro, en-gb, speed 0.86), slow painted night scenes (scenes.py),
soft rain + drone bed, chapter cards. 45–55 min per video. Repo folder: /home/claude/dray-x-finance-/sleepy (the Dray x finance channel itself is PAUSED — never upload there).

## Steps
1. Setup (repo root /home/claude/dray-x-finance-): `bash tools/setup.sh` (kokoro models) and
   `pip install --break-system-packages -q cairocffi opencv-python-headless`.
2. Topic: first line of sleepy/TOPICS.md not listed in sleepy/EPISODES.md. Slug = short lowercase-dashes.
3. RESEARCH (required): WebSearch/WebFetch 3+ reputable sources (encyclopedias, museums, universities, major history sites).
   Save sleepy/episodes/<slug>/sources.md. Only state things the sources support; say "historians think" / "probably" for uncertain parts.
4. SCRIPT: write sleepy/episodes/<slug>/script.json (see build.py docstring). Rules (STYLE below). 5,500–6,500 words in 7–10 chapters.
   Each chapter has a "scene" spec using the layer names in scenes.py that fit the place (e.g. Egypt: dusk + pyramids + palms; Vikings: night + mountains + sea + ship + snow).
   "thumb": 2 lines, line 1 = 2–4 words (the place/era), line 2 = short calm hook ("fall asleep in 1350"). title_full = the YouTube title (see TITLES).
5. BUILD: `python3 sleepy/build.py sleepy/episodes/<slug>` (TTS ~35–45 min — run it in the background and poll). Must print DONE with 40–60 min and < 90 MB.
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
