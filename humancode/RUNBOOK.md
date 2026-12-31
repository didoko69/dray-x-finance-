# Human Code Psychology — daily run (the scheduled task reads this)
Channel: "human code psychology" (handle @usmanislam-b2b, being renamed), channel id **UCswWMfbvoOHIgZdut4ouf2g**.
Owner: Daniel (Nigeria). He handed full control to Claude; he does NOT review before posting, so you are the quality gate.
Niche: psychology / human behaviour, modelled on Decoded Minds (@decodedmindsss): "Every Level of ___", "X vs Y", "Every ___ Explained".
Format: 8–9.5 min 16:9 1080p narrated motion-graphics video. STICK-MAN characters (person() in engine/gfx.py: round white head, thick black outline, thin outlined limbs, expressive brows — same look as the thumbnails) on a dark navy stage, gold accents,
a motion graphic for EVERY line (never text-only for long), camera push/pan, sound effects, soft music, subtitles, end screen.
Repo folder: /home/claude/dray-x-finance-/humancode (Dray x finance itself is paused — never upload there).

## Fixed values
- YouTube: Zapier YouTube connection **02601103-e2ec-8fed-94f8-62e8477ca062** ONLY (Daniel's other connections are other channels:
  Divine 0215c091…, Dray 02809199…, Splendid 026a2672…, Sleepy 0289dfcb… — never use them here).
- Email: Zapier Gmail to didoko289@gmail.com.
- Hosting: orphan branch `media-humancode` of didoko69/dray-x-finance- (force-push each run). Ready videos: branch `humancode-ready`.

## Growth rules
Read humancode/GROWTH.md before writing each script and title: it lists why views are low and the title/topic patterns that are working for growing channels in this niche.

## Steps
1. Setup (repo root): `bash tools/setup.sh` then `pip install --break-system-packages -q cairocffi`.
   Kokoro: `export KOKORO_MODEL=$PWD/tts/kokoro.onnx KOKORO_VOICES=$PWD/tts/voices.bin`.
2. Pick the row: humancode/TOPICS.md, first id not in humancode/EPISODES.md. Also check the channel's latest uploads
   (Zapier YouTube find_video, channel_id UCswWMfbvoOHIgZdut4ouf2g, order date) so the same title is never uploaded twice.
3. If the row is **ready**: `git fetch --depth 1 origin humancode-ready && git show origin/humancode-ready:<file>` is not needed —
   upload straight from https://raw.githubusercontent.com/didoko69/dray-x-finance-/humancode-ready/<slug> (video) and the thumbnail
   (`humancode-ready/v1.jpg`, or for thumbs/DayNN.jpg use https://raw.githubusercontent.com/didoko69/dray-x-finance-/main/humancode/thumbs/DayNN.jpg).
   Write the description/tags as in step 8. Go to step 9.
4. If the row is **build**: RESEARCH first (WebSearch/WebFetch, 3+ reputable sources: university/psychology org/journal/encyclopedia).
   Save humancode/episodes/<slug>/sources.md. Never invent studies, numbers, names or quotes. Hedge contested findings
   ("researchers still debate…"). No diagnosing the viewer; add "only a professional can diagnose" if you name disorders.
5. SCRIPT: write humancode/episodes/<slug>/beats.py (same structure as episodes/d01-every-level-of-intelligence/beats.py).
   MODEL SCRIPT = episodes/v1-every-level-of-discipline/beats.py — Daniel's favorite. Read it first and copy its STYLE (not its words):
   a 2 AM-style relatable scene in the first line, "you're not X, you're Y", a numbered ladder ("most people never get past level three"),
   "You'll know you're here if…", everyday examples the viewer has lived. For "X vs Y" and "Every ___ Explained" topics, still structure
   them as a ranked ladder of rounds/levels with the same voice and the same "which one are you?" feeling.
   - 1,150–1,300 spoken words (that is ~8.3–9.5 min at speed 0.93 — check with the word count, add beats if short).
   - HOOK (first 30 s): a relatable scene or surprising contrast, "you're not X, you're Y", then a promise and an open loop ("level ten is not what you think").
   - Each level/round: a card beat, then 2–4 beats with RELATABLE everyday examples and one "You'll know you're here if…" line.
   - A mid-video rehook ("most people stop here… the next levels…"), one QUICK TEST quiz near the end, then the comment + subscribe ask.
   - Second person, short sentences, no filler, American English. Every script is new writing (YouTube demonetizes repetitive mass content).
6. SCENES: write humancode/episodes/<slug>/scenes.py. Import the engine (`from lib_v2scenes import *`, `from lib_v3scenes import tag, heart, …, SCENES as _V3`).
   You may reuse generic scenes (big_text, stairs, level_card, subscribe), but at least 60% of beats must use scenes written for THIS topic
   that SHOW what the line says (objects, characters acting, charts, before/after). Look at d01's scenes.py for the style and helpers
   (person() draws the 3D character; tag(), board(), bubble(), thought(), arrow(), check(), phone(), table(), laptop(), brain(), house()…).
   Keep everything inside y 120–920 (subtitles sit at the bottom). Text must never overlap.
7. CHECK + BUILD (from the episode folder, EP=$PWD):
   - Voice: `EP=$PWD python3 ../../engine/voice_inc.py` (background + poll; ~15–25 min). Narrator am_fenrir, speed 0.93.
   - Stills: `EP=$PWD python3 ../../engine/render.py stills 0:0.8 1:0.8 …` for EVERY beat → contact sheets → LOOK at them; fix overlaps,
     cut-off figures, empty frames, wrong characters. Do not skip this.
   - Render (two processes): `EP=$PWD python3 ../../engine/render.py beats 0 2 &` and `… beats 1 2 &`; then `EP=$PWD python3 ../../engine/endscreen.py`,
     `EP=$PWD python3 ../../engine/sfx.py`, music `python3 ../../engine/music.py 560` (writes music.wav in cwd),
     concat work/beats_mp4/*.mp4 (concat demuxer, -c copy), mix: voice chain
     `highpass=f=70,equalizer=f=180:t=q:w=1:g=3,equalizer=f=3500:t=q:w=1.5:g=2,acompressor=threshold=-18dB:ratio=3:attack=10:release=120,aecho=0.8:0.5:30:0.08,loudnorm=I=-16:TP=-1.5`,
     music volume 0.08, sfx volume 0.6, video re-encoded libx264 veryfast crf 25, AAC 160k, +faststart.
     If the voice is under 7:55 before the 20 s end screen, slow it with atempo (0.95–0.97) and scale meta.json times, as done for d01.
   - Final must be ≥ 8:05 (mid-roll ads), ≤ 10:30, < 60 MB. Look at 4 frames of the final file before uploading.
8. PACKAGE: title from TOPICS.md (≤ 70 chars). Description: 2–3 hook sentences, "Which one are you? Tell me in the comments.",
   "This video is for education only." (+ "Only a trained professional can diagnose anyone." if disorders are named), chapters from meta.json
   (0:00 Intro, each level/round, quiz), 3 hashtags (#psychology + 2 topic tags). Tags: 10–15, topic first, then psychology, human behavior,
   self improvement, mindset. Category 27 (Education).
9. HOST (build rows): orphan branch media-humancode:
   rm -rf /home/claude/media && mkdir /home/claude/media && cd /home/claude/media && git init -q -b media-humancode
   cp <final.mp4> video.mp4 && cp <thumb 1280x720 jpg> thumbnail.jpg && git add -A && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "media <id>"
   git remote add origin https://github.com/didoko69/dray-x-finance- && git push -q -f origin media-humancode
   Upload from the commit-SHA raw URL (https://raw.githubusercontent.com/didoko69/dray-x-finance-/<sha>/video.mp4) and check it returns 200.
10. UPLOAD: Zapier YouTube upload_video with connection 02601103-e2ec-8fed-94f8-62e8477ca062 — call it through
   `execute_zapier_write_action` (selected_api YouTubeV4CLIAPI, action upload_video, connection_id 02601103-e2ec-8fed-94f8-62e8477ca062).
   NEVER use the direct `youtube_upload_video` / `youtube_update_video_thumbnail` tools: they run on the DEFAULT connection (Divine 0215c091…),
   which put the 2026-12-29 upload on the wrong channel. Thumbnail: action upload_video_thumbnail, same connection_id. Fields: title, description, tags, video URL, thumbnail URL,
   privacy_status public, category_id 27, made_for_kids false, default_language en, notify_subscribers FALSE (Daniel's rule: the old subscribers are an Urdu Shorts audience — never notify them; let YouTube find the new audience). Keep the 33 old Urdu videos private; never make them public again.
   Verify the response channelId == UCswWMfbvoOHIgZdut4ouf2g. ALWAYS run upload_video_thumbnail (video_id + the same thumbnail URL) right after the upload, even if the upload response lists thumbnails — upload_video alone left the 2026-12-20 video on the auto-frame.
   After any error, list the channel's latest videos before retrying — never upload twice. Retry at most once.
   AI disclosure: the voice is synthetic; set "contains synthetic media" if the action offers it, otherwise mention in the email that Daniel
   should tick "Altered or synthetic content" in Studio.
11. LOG: append `YYYY-MM-DD | <id> | <title> | <video id> | <m:ss>` to humancode/EPISODES.md; commit + push main
   (`git -c push.negotiate=true push`). Never commit work/ or out/.
12. EMAIL Daniel (Zapier Gmail): subject "✅ Human Code: <title>", body: link, length, and anything he must do. SendUserMessage the same.
   On failure: do NOT upload; subject "⚠️ Human Code video failed" + reason.
