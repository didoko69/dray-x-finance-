TITLE = "Every Level of Focus (Distracted to Locked In)"
# (spoken text, scene, args)
BEATS = [
 # HOOK
 ("It's nine PM. You open your laptop to finally work on the thing that actually matters.", "laptop_night", {"phase": 1}),
 ("Two minutes later, you're holding your phone. You don't even remember picking it up.", "laptop_night", {"phase": 2}),
 ("An hour later, the document still says the same first sentence.", "same_sentence", {}),
 ("Here's the truth. You're not lazy, and you're not broken. Your attention has been trained. And anything that was trained can be trained back.", "big_text", {"lines": ["YOU'RE NOT BROKEN.", "YOU'RE TRAINED."], "hl": 1}),
 ("Because focus has ten levels. And most people today never get past level three.", "stairs", {"mode": "reveal", "mark": 3}),
 ("By the end of this video, you'll know exactly which level you're on, and how to climb to the next one. And level ten is not what you think.", "stairs", {"mode": "question"}),
 ("So let's start at the very bottom.", "stairs", {"mode": "bottom"}),

 # L1
 ("Level one. Hijacked.", "level_card", {"n": 1, "name": "HIJACKED"}),
 ("At level one, your attention doesn't really belong to you. It belongs to whatever buzzes the loudest.", "notifications", {}),
 ("A message. A like. A sale. A breaking headline. Each one pulls you away for just a second, and every second feels harmless.", "pull_strings", {}),
 ("But the apps on your phone are built by teams whose job is to keep you looking. At level one, you're not choosing what to look at. You're being chosen.", "magnet", {}),
 ("You'll know you're here if you reach for your phone at every red light, every elevator ride, every quiet second.", "reach_moments", {}),

 # L2
 ("Level two. Juggling.", "level_card", {"n": 2, "name": "JUGGLING"}),
 ("At level two, you feel productive. Email open, music playing, three tabs, and one eye on the group chat.", "juggler", {}),
 ("You think you're multitasking. But you're really switching, back and forth, very fast.", "switch_flicker", {}),
 ("And every switch has a cost. Psychologist David Meyer has said these tiny mental blocks can eat up as much as forty percent of your productive time.", "time_bar", {}),
 ("In a Stanford study, heavy media multitaskers were worse at ignoring distractions, not better. One researcher said, everything distracts them.", "filter_test", {}),
 ("You'll know you're here if you end the day exhausted, and can't name one thing you actually finished.", "big_text", {"lines": ["EXHAUSTED.", "NOTHING FINISHED."], "hl": 1, "top": "YOU'RE HERE IF..."}),

 # L3
 ("Level three. Restless.", "level_card", {"n": 3, "name": "RESTLESS"}),
 ("Researcher Gloria Mark has spent years timing how long people stay on one screen before switching. In 2004, it was about two and a half minutes.", "screen_timer", {"phase": 1}),
 ("Around 2012, it was seventy five seconds. In recent years, it's about forty seven seconds.", "screen_timer", {"phase": 2}),
 ("That's level three. You start a video, then skip ahead. You open a book, and check how many pages are left in the chapter.", "skip_ahead", {}),
 ("And often, nothing forces the switch. No alarm, no emergency. Just a tiny itch to see something new.", "itch", {}),
 ("Silence starts to feel uncomfortable. So you fill every gap. A podcast while you cook. A video while you eat.", "fill_gaps", {}),
 ("You'll know you're here if you watch videos at double speed, and still feel impatient.", "speed_2x", {}),

 # L4
 ("Level four. Wandering.", "level_card", {"n": 4, "name": "WANDERING"}),
 ("Here, you can finally put the phone down. But your mind keeps leaving anyway.", "mind_leave", {}),
 ("Your body is in the room. But your mind is replaying an argument from last week, or planning a trip you'll never take.", "body_mind", {}),
 ("Harvard researchers used an app to check in on about two thousand people at random moments. Almost half the time, their minds were somewhere other than what they were doing.", "random_ping", {}),
 ("And it didn't make them happier. As the researchers put it, a human mind is a wandering mind, and a wandering mind is an unhappy mind.", "quote_card", {}),
 ("You'll know you're here if you read a whole page, reach the bottom, and have no idea what it said.", "page_blank", {}),
 ("Most people live somewhere between levels one and four. But the next three levels are where focus stops being a fight.", "stairs", {"mode": "highlight", "hl": [5, 6, 7], "at": 4}),

 # L5
 ("Level five. Guarded.", "level_card", {"n": 5, "name": "GUARDED"}),
 ("At level five, you stop trying to beat distraction with willpower, and start removing it. Notifications off. Phone face down. Even better, in another room.", "phone_away", {}),
 ("You start treating your attention like money. You don't leave it lying on the table for anyone to grab.", "attention_wallet", {}),
 ("One well known study found people scored better on memory tests with their phone in another room. Later attempts to repeat it didn't find the same effect, so scientists still debate it.", "study_debate", {}),
 ("So test it yourself. Work for one hour with your phone in another room, and notice how often your hand still reaches for it.", "hand_reach", {}),
 ("You'll know you're here if you protect your focus before you need it.", "shield_desk", {}),

 # L6
 ("Level six. Single.", "level_card", {"n": 6, "name": "SINGLE"}),
 ("At level six, you do one thing at a time. And you finish it before you start the next.", "one_task", {}),
 ("Because when you jump away from an unfinished task, part of your mind stays behind. Researcher Sophie Leroy calls this attention residue.", "residue", {}),
 ("Her simple fix. Before you switch, write one line about where you stopped and what comes next. Then your brain can let it go.", "ready_note", {}),
 ("It feels slower. It's actually faster, because you stop paying the switching cost from level two.", "slow_fast", {}),
 ("You'll know you're here if people ask how you get so much done, and you're not even rushing.", "calm_done", {}),

 # L7
 ("Level seven. Deep.", "level_card", {"n": 7, "name": "DEEP"}),
 ("At level seven, you can stay with one hard problem for an hour or more, without checking anything.", "deep_dive", {}),
 ("No second screen. No group chat open in the corner. Nothing on the desk except the one thing you're working on.", "clean_desk", {}),
 ("The first few minutes still feel heavy, like pushing a stalled car. That's exactly where most people give up and grab the phone.", "push_car", {"phase": 1}),
 ("But you've learned that the heavy part passes. Keep pushing, and the work starts rolling on its own.", "push_car", {"phase": 2}),
 ("You'll know you're here if you look up, and an hour has passed without you noticing.", "clock_jump", {}),

 # L8
 ("Level eight. Flow.", "level_card", {"n": 8, "name": "FLOW"}),
 ("Psychologists call this state flow. It is when you are so absorbed in what you're doing that the rest of the world seems to fade away.", "flow_state", {}),
 ("Athletes call it being in the zone. Musicians, writers and surgeons describe the same feeling.", "zone_people", {}),
 ("Flow tends to show up when the challenge matches your skill. Too easy, and you get bored. Too hard, and you get anxious.", "flow_chart", {}),
 ("Clear goals and instant feedback help too. That's why a video game can hold you for hours, while homework can't hold you for ten minutes.", "game_vs_homework", {}),
 ("You'll know you're here if you finish something hard, and you're not drained. You want to keep going.", "energy_up", {}),

 # L9
 ("Level nine. Rhythm.", "level_card", {"n": 9, "name": "RHYTHM"}),
 ("At level nine, you accept that focus runs out. So you stop pretending it doesn't.", "focus_tank", {}),
 ("You don't wait until you burn out to rest. You rest so you don't burn out.", "rest_cycle", {}),
 ("You work in blocks, then you truly rest. A walk, not a scroll. Because scrolling isn't rest for your attention. It's just more input.", "walk_vs_scroll", {}),
 ("And you protect your sleep. Gloria Mark points out that people who are short on sleep tend to have shorter attention spans.", "sleep_moon", {}),
 ("You'll know you're here if you save your best hours for your hardest work.", "schedule", {}),

 # L10
 ("Level ten. Chosen.", "level_card", {"n": 10, "name": "CHOSEN"}),
 ("And here's the twist. Level ten isn't about focusing harder. It's about choosing what deserves your attention at all.", "big_text", {"lines": ["NOT FOCUSING HARDER.", "CHOOSING WHAT MATTERS."], "hl": 1}),
 ("Most people never ask that question. They just hand their attention to whatever asks for it first.", "who_asks", {}),
 ("Because whatever you pay attention to, that's what your days are made of. Your attention is your life.", "days_made", {}),
 ("So at level ten, you can lock in for hours. And you can also close the laptop, put the phone away, and be fully there when someone you love is talking.", "present_dinner", {}),
 ("Not more focused. Focused on the right things.", "big_text", {"lines": ["NOT MORE FOCUSED.", "FOCUSED ON THE RIGHT THINGS."], "hl": 1}),

 # QUIZ
 ("Quick test. You sit down to work, and your phone buzzes. A, you check it right away. B, you leave it, but keep wondering who it was. C, it's already in another room, so you never even hear it.", "quiz", {"lines": ["A · Check it right away", "B · Leave it, keep wondering", "C · Never even hear it"]}),
 ("A is level one. B is level four. C is level five or higher. Be honest. Which one did you pick?", "quiz_answer", {}),

 # OUTRO
 ("So, which level are you on? Hijacked at one? Restless at three? Wandering at four?", "stairs", {"mode": "outro"}),
 ("If you're low on the ladder, here's the good news. Attention can be trained, one distraction free hour at a time.", "stairs", {"mode": "next"}),
 ("Comment your level below. And subscribe, because every day, we decode a new part of the human mind.", "subscribe", {"msg": "I'm on level ___"}),
]
