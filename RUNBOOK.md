# Automated daily video run (scheduled task reads this)

Owner: Daniel. He does NOT review before posting — you are the quality and accuracy gate. If anything fails or a fact can't be verified, do not upload; email him.

1. Setup: repo at /home/claude/dray-x-finance-. `cd` there and run `bash tools/setup.sh` and install the fonts: `mkdir -p /usr/share/fonts/truetype/google-fonts/ofl/anton && cp fonts/Anton-Regular.ttf /usr/share/fonts/truetype/google-fonts/ofl/anton/`.
2. Pick the topic: FIRST check UPCOMING.md — if it has a "planned" row, take the earliest one (slug + title are locked). Otherwise: read CHANNEL.md (format + accuracy rules + past videos), TOPICS.md (backlog), EPISODES.md (posted log), PERFORMANCE.md (latest "Apply next").
   Take the first unused backlog topic unless PERFORMANCE.md says otherwise. Slug = short lowercase name (e.g. theranos).
   Before writing, check the channel's latest uploads (Zapier YouTube find_video, channel_id UCkjJPV_cO6KI9ujVdd4tBDw, order date) so you never repeat a topic.
3. RESEARCH (mandatory): WebSearch + WebFetch at least 3 independent reputable sources (news agencies, court/regulator documents, major papers, Wikipedia only as a pointer).
   Check the CURRENT status (court cases, people, companies) as of today. Write episodes/<slug>/sources.md with every URL used.
4. Plan the story with STORY.md (story studio — mandatory), write the script, do the STORY.md self-review and save episodes/<slug>/story_check.md (all 8+, accuracy 10). Then write episodes/<slug>/shots.py (copy the helper block from episodes/wirecard/shots.py). 1,350–1,900 words, 4–6 chapters, sourced numbers only, allegations as allegations.
   Thumbnail: if thumbs/<slug>.jpg or .png exists it is Daniel's own thumbnail — use it (resize 1280x720 JPEG < 2 MB, no edits). Otherwise follow THUMBNAILS.md — write episodes/<slug>/pro_thumb.json; after make.sh run `python3 tools/pro_thumb.py <slug>` (overwrites out/<slug>/thumbnail.jpg) and check it full size and at 320x180. Also keep a simple episodes/<slug>/thumb.json (make.sh needs it) and package.json {"title","description","tags","pinned_comment"}.
   Title pattern (changed 2026-11-28 — "X Explained:" titles got almost no clicks): curiosity first, a person or a shocking number, the company name at the end or in brackets, ≤ 60 chars. Examples: "He Lost $20 Billion in 2 Days — The Archegos Story", "One Trader Secretly Destroyed a 233-Year-Old Bank". Never start with "<Topic> Explained". The title must be true and the video must deliver it. Description: line 1 = the exact question people search (e.g. "Why do lottery winners go broke?") — also say it in the first 20 s of narration and use it in 3 tags (2026-11-29: search is the #1 traffic source); then 2-line hook, summary, chapters, sources note, "new money stories every day", 3 hashtags. 12–18 tags.
5. Frame check (ENGINE.md "Checking before the full render"): look at ~12 frames incl. every card type you used. Fix overflowing text, hidden faces, empty frames.
6. `bash tools/make.sh <slug>` (~30–45 min). Check out/<slug>/video.mp4: duration 8.5–14 min, extract 6 frames with ffmpeg and look at them, check work/<slug>/thumb_small.jpg is readable.
7. Commit episodes/<slug>/ + TOPICS.md (mark used) and push to main.
8. Host files on the orphan `media` branch (replaced every run):
   ```
   rm -rf /home/claude/media && mkdir /home/claude/media && cd /home/claude/media && git init -q -b media
   cp /home/claude/dray-x-finance-/out/<slug>/video.mp4 /home/claude/dray-x-finance-/out/<slug>/thumbnail.jpg .
   git add -A && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "media <slug>"
   git remote add origin https://github.com/didoko69/dray-x-finance- && git push -q -f origin media
   curl -sI https://raw.githubusercontent.com/didoko69/dray-x-finance-/media/video.mp4 | head -1   # must be 200 (wait ~10 s if 404)
   ```
9. Upload with Zapier YouTube upload_video using the Dray x finance connection — NEVER the Divine survival one (0215c091-44e6-8b0b-ad3e-0c5621e4c474).
   Find it: list_zapier_connections(YouTubeV4CLIAPI); for each connection run find_channel (no params, connection_id=<id>) and pick the one whose channel id is
   UCkjJPV_cO6KI9ujVdd4tBDw. Write that id into ZAPIER.md. If NO connection owns that channel: do not upload — email Daniel the finished video link
   (https://raw.githubusercontent.com/didoko69/dray-x-finance-/media/video.mp4), thumbnail link and the package text, and remind him to connect Dray x finance in Zapier.
   Parameters: title, description, video=https://raw.githubusercontent.com/didoko69/dray-x-finance-/media/video.mp4, thumbnail=…/media/thumbnail.jpg,
   tags, privacy_status "public", category_id "27" (Education), made_for_kids "false", default_language "en", notify_subscribers "true".
   Verify the response channelId == UCkjJPV_cO6KI9ujVdd4tBDw. If the thumbnail didn't apply, use upload_video_thumbnail with the same connection_id.
10. Mark the UPCOMING.md row "posted". Update EPISODES.md (date, slug, title, video id/URL) and push.
10b. SHORT (every run — Shorts are where this channel's views come from): cut a 45–52 s vertical Short (shocking number on screen in the first second) from the cold open / most shocking moment.
   `ffmpeg -ss <start> -t <dur> -i out/<slug>/video.mp4 -filter_complex "[0:v]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,boxblur=20:2,eq=brightness=-0.15[bg];[0:v]scale=720:-2[fg];[bg][fg]overlay=0:(H-h)/2,drawtext=fontfile=/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf:text='<3-5 WORD HOOK>':fontcolor=#f2c418:fontsize=78:borderw=6:bordercolor=black:x=(w-tw)/2:y=170" -c:v libx264 -preset veryfast -crf 26 -c:a aac -b:a 128k out/<slug>/short.mp4`
   Start the Short on a line that hooks without context; end on a cliffhanger line that names the long video's hook, then a 3 s end card "FULL STORY ▶ ON THE CHANNEL" (Anton, #f2c418, centered; add with a second drawtext enable='gte(t,<dur-3>)') (2026-12-06: Shorts viewers were not crossing to the long video). Push short.mp4 to the media branch too (same commit as video.mp4, or a second force-push after the main upload), check HTTP 200,
   then upload_video with the same Dray connection: title in the proven pattern "<Name>: The <$ number> <everyday thing / person> That <twist> #shorts" (≤ 60 chars; 2026-12-06 winners: "Powerball: The $315M Win He Wished He'd Torn Up #shorts" 212 views, "Terra Luna: The $1 Coin That Crashed in One Week #shorts" 163). Audience is US: always US dollars (convert £/€, say "about"), lead with something relatable (a win, a coin, a paycheck, a person's regret), never an insider name + foreign currency (Barings "£827M" got 4 views), description "Full story: https://www.youtube.com/watch?v=<main id>" + 3 hashtags, same tags, public, category 27, made_for_kids false. Add the Short id to EPISODES.md.
11. Email Daniel via Zapier Gmail to didoko289@gmail.com: subject "✅ Dray x finance: <title>", body = link + pinned comment text.
On failure: no upload; email "⚠️ Dray x finance video failed" with the reason.

## Thumbnail stock check (every run, before the email)
Daniel makes his own thumbnails in an external app and sends them in batches of 7 per channel (14 total). After posting, count the "planned" UPCOMING.md rows that still have their own thumbs/<slug>.jpg/.png.
If 2 or fewer are left (or 0 planned rows remain): add the NEXT 7 rows to UPCOMING.md (dates, <slug>, exact title, 2–4 word thumbnail text — follow STORY.md/PERFORMANCE.md), commit + push, and put at the TOP of the email:
"⚠️ Only N of your thumbnails left — please send the next 7" followed by one ready-to-paste image prompt per new row (16:9, 1280x720, the thumbnail text, scene description, no real people's faces, no logos; style = the same as the thumbnails already in thumbs/).
Also SendUserMessage the same alert. Keep doing it every run until his new images are in thumbs/.
