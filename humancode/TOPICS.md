# Human Code Psychology — upload queue
Take the FIRST row whose id is not in EPISODES.md. One video per day.
"ready" rows are finished videos on the `humancode-ready` branch: just upload them (no build).
"build" rows: write + build the video (RUNBOOK.md), using Daniel's thumbnail thumbs/DayNN.jpg.

| id | type | title (YouTube) | thumbnail | slug |
|---|---|---|---|---|
| v1 | ready | Every Level of Discipline (Which One Are You?) | humancode-ready/v1.jpg | v1.mp4 |
| v2 | ready | Psychopath vs Sociopath: The Calm One Is Worse | humancode-ready/v2.jpg | v2.mp4 |
| d01 | ready | Every Level of Intelligence (IQ 70 to IQ 200) | thumbs/Day01.jpg | d01.mp4 |
| d02 | build | Introvert vs Extrovert vs Ambivert: Which One Are You? | thumbs/Day02.jpg | d02-introvert-extrovert-ambivert |
| d03 | build | Every Brain Glitch That Fools You (Your Brain Is Lying) | thumbs/Day03.jpg | d03-brain-glitches |
| d04 | build | Every Manipulation Tactic Explained (They're Controlling You) | thumbs/Day04.jpg | d04-manipulation-tactics |
| d05 | build | Narcissist vs Psychopath: Who Is More Dangerous? | thumbs/Day05.jpg | d05-narcissist-vs-psychopath |
| d06 | build | Every Level of Confidence | thumbs/Day06.jpg | d06-every-level-of-confidence |
| d07 | build | IQ vs EQ: Which One Actually Wins? | thumbs/Day07.jpg | d07-iq-vs-eq |
| d08 | build | Every Level of Focus (Distracted to Locked In) | thumbs/Day08.jpg | d08-every-level-of-focus |
| d09 | build | Dark Psychology Tricks Used on You Every Day | thumbs/Day09.jpg | d09-dark-psychology-tricks |
| d10 | build | Rich Mindset vs Poor Mindset: It's in Your Head | thumbs/Day10.jpg | d10-rich-vs-poor-mindset |
| d11 | build | Every Level of Attraction (Why People Like You) | thumbs/Day11.jpg | d11-every-level-of-attraction |
| d12 | build | Overthinker vs Underthinker: Which One Are You? | thumbs/Day12.jpg | d12-overthinker-vs-underthinker |
| d13 | build | Every Personality Type Explained (Which One Are You?) | thumbs/Day13.jpg | d13-personality-types |
| d14 | build | Every Level of Memory (Your Memory Is Fake) | thumbs/Day14.jpg | d14-every-level-of-memory |
| d15 | build | Every Level of Happiness (What Actually Works) | thumbs/Day15.jpg | d15-every-level-of-happiness |
| d16 | build | Every Body Language Sign Explained (They're Telling You Everything) | thumbs/Day16.jpg | d16-body-language |
| d17 | build | People Pleaser vs Confident Person: Who Really Wins? | thumbs/Day17.jpg | d17-people-pleaser-vs-confident |
| d18 | build | Every Level of Emotional Maturity | thumbs/Day18.jpg | d18-every-level-of-emotional-maturity |
| d19 | build | Every Type of Liar Explained (How to Spot Them) | thumbs/Day19.jpg | d19-types-of-liars |
| d20 | build | Night Owl vs Early Bird: Which One Are You? | thumbs/Day20.jpg | d20-night-owl-vs-early-bird |
| d21 | build | Every Level of Loneliness | thumbs/Day21.jpg | d21-every-level-of-loneliness |
| d22 | build | Every Level of Mental Toughness | thumbs/Day22.jpg | d22-every-level-of-mental-toughness |
| d23 | build | Psychology of People Who Sleep With Their Phone Next to Them | thumbs/Day23.jpg | d23-sleep-with-phone |
| d24 | build | How to Make People Like You Instantly, According to Psychology | thumbs/Day24.jpg | d24-make-people-like-you |
| d25 | build | Every Feeling You Thought Only You Had, Explained | thumbs/Day25.jpg | d25-every-feeling-explained |
| d26 | build | Psychology of People Who Go Quiet When They're Angry | thumbs/Day26.jpg | d26-quiet-when-angry |
| d27 | build | How to Read Anyone Instantly (Psychology Explains) | thumbs/Day27.jpg | d27-read-anyone |
| d28 | build | Learn Anything So Fast It Feels Unfair (Psychology of Learning) | thumbs/Day28.jpg | d28-learn-anything-fast |
| d29 | build | Psychology of People Who Talk to Themselves | thumbs/Day29.jpg | d29-talk-to-themselves |
| d30 | build | Why You Fall for People Who Don't Want You, According to Psychology | thumbs/Day30.jpg | d30-fall-for-unavailable |

Thumbnails: Day09–Day22 are Daniel's new stick-man Flow thumbnails (received 2026-12-31). Use them as they are. If a row has no thumbnail file when its day comes, email Daniel and build a pro_thumb.py thumbnail.
When only 3 "build" rows are left without EPISODES entries, add to the email: "Thumbnails are running out — please send the next batch."
When all rows are used: pick a new topic yourself in the same formats ("Every Level of ___", "X vs Y", "Every ___ Explained"),
add it as the next row, and make the thumbnail with engine/thumb tools (no Daniel thumbnail), and tell Daniel in the email.
