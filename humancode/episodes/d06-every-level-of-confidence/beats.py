TITLE = "Every Level of Confidence"
# (spoken text, scene, args)
BEATS = [
 # HOOK
 ("You're in a meeting. You know the answer. You've known it for five minutes. And you still don't say it.", "meeting_silent", {"phase": 1}),
 ("Then someone else says it. Out loud. Same idea. And everyone nods.", "meeting_silent", {"phase": 2}),
 ("You're not shy. You're not weak. You're just running on the wrong kind of confidence.", "big_text", {"lines": ["YOU'RE NOT SHY.", "WRONG KIND OF CONFIDENCE."], "hl": 1}),
 ("Because confidence has ten levels. And most people never get past level four.", "stairs", {"mode": "reveal", "mark": 4}),
 ("And here's the twist. The loudest person in the room is usually not at the top. Level ten is a lot quieter than you think.", "loud_vs_quiet", {}),
 ("So let's start at the very bottom.", "stairs", {"mode": "bottom"}),

 # L1
 ("Level one. Hiding.", "level_card", {"n": 1, "name": "HIDING"}),
 ("At level one, you rehearse your order three times before the waiter comes. And when they say, enjoy your meal, you still say, you too.", "restaurant", {}),
 ("You don't text first. You don't ask the question. You stay quiet, so nobody can judge you.", "avoid_list", {"items": ["Text first", "Ask the question", "Speak up"]}),
 ("And the waiter? He forgot it before he reached the kitchen. You'll still be replaying it at 2 AM.", "replay_2am", {}),
 ("Hiding feels safe. But psychologists who study anxiety see the same loop again and again. You avoid the thing, you feel relief, and next time the fear is a little bigger.", "avoid_loop", {}),
 ("You'll know you're here if you've ever let a call go to voicemail, just so you wouldn't have to talk.", "voicemail", {}),

 # L2
 ("Level two. Faking.", "level_card", {"n": 2, "name": "FAKING"}),
 ("At level two, you've heard the advice. Fake it till you make it. So you stand tall, talk loud, and laugh a little too hard.", "fake_mask", {}),
 ("You might have heard of power posing. Stand like a superhero for two minutes, and early research claimed it could even change your hormones.", "power_pose", {"phase": 1}),
 ("But a larger study in 2015 couldn't find those effects. Posing may make you feel a bit more powerful. It can't give you skills you don't have yet.", "power_pose", {"phase": 2}),
 ("Faking is a costume. It works, right up until someone asks a follow-up question.", "costume", {}),
 ("You'll know you're here if every party leaves you exhausted, because you were performing the whole time.", "drained", {}),

 # L3
 ("Level three. Borrowed.", "level_card", {"n": 3, "name": "BORROWED"}),
 ("At level three, you do feel confident. But only when someone gives it to you. A compliment. A good grade. Fifty likes in the first hour.", "likes_meter", {}),
 ("Your confidence works like a phone on low battery. Fine while it's plugged in. Dead the moment the praise stops.", "praise_plug", {}),
 ("And that's not a flaw. Praise feels good to everyone. The problem starts when praise is the only fuel you have.", "fuel_only", {}),
 ("A hundred people can be kind, and one bad comment still ruins your whole day.", "one_bad_comment", {}),
 ("You'll know you're here if you check who viewed your story before you check how you actually feel.", "story_views", {}),

 # L4
 ("Level four. Loud.", "level_card", {"n": 4, "name": "LOUD"}),
 ("Level four is where people finally feel sure of themselves. A little too sure.", "too_sure", {}),
 ("You watch one video about investing, and suddenly you're explaining the stock market at a family dinner.", "dinner_expert", {}),
 ("In a famous 1999 study, Kruger and Dunning tested people on things like logic and grammar. The lowest scorers, around the twelfth percentile, guessed they were around the sixty second.", "dk_chart", {}),
 ("Researchers still debate how big that effect really is. But you've met this person. And at some point, you probably were this person.", "mirror_loud", {}),
 ("You'll know you're here if you can't remember the last time you said, I don't know.", "big_text", {"lines": ["\"I DON'T KNOW.\"", "NEVER SAID IT."], "hl": 0, "top": "YOU'RE HERE IF..."}),
 ("Most people stop around here. Hiding, or loud. But the next levels are where real confidence is built. And it starts with a crash.", "stairs", {"mode": "highlight", "hl": [5, 6, 7], "at": 4}),

 # L5
 ("Level five. Doubt.", "level_card", {"n": 5, "name": "DOUBT"}),
 ("At level five, you learn enough to see how much you don't know. And your confidence drops.", "confidence_dip", {}),
 ("You finally get the job, and every morning you think, any day now, they'll find out I don't belong here.", "impostor_desk", {}),
 ("Psychologists Pauline Clance and Suzanne Imes named this the impostor phenomenon in 1978. And it's common. Depending on the study, as many as eighty two percent of people report feeling it.", "impostor_stat", {}),
 ("They first described it in high-achieving women. Since then, researchers have found it in students, doctors, and all kinds of workers.", "impostor_women", {}),
 ("Here's the strange part. Level five feels worse than level four, but it's actually higher. Doubt means you've finally started seeing clearly.", "feels_vs_is", {}),
 ("You'll know you're here if you're good at what you do, and you still feel like you're faking it.", "big_text", {"lines": ["GOOD AT IT.", "STILL FEEL LIKE A FAKE."], "hl": 1, "top": "YOU'RE HERE IF..."}),

 # L6
 ("Level six. Proof.", "level_card", {"n": 6, "name": "PROOF"}),
 ("At level six, you stop waiting to feel confident, and start collecting evidence.", "evidence_jar", {}),
 ("Psychologist Albert Bandura called this self-efficacy. Your belief that you can actually do the thing. And he argued its most powerful source isn't pep talks. It's doing the thing, and succeeding.", "bandura", {}),
 ("Watching someone like you succeed helps. Encouragement helps. But nothing convinces your brain like your own small wins.", "small_wins", {}),
 ("One push-up. One hard conversation. One message sent. Each one is a receipt your brain can't argue with.", "receipts", {}),
 ("So start so small it feels silly. The size of the win doesn't matter. The proof does.", "big_text", {"lines": ["THE SIZE DOESN'T MATTER.", "THE PROOF DOES."], "hl": 1}),
 ("You'll know you're here if you can say, I've done harder things than this. And actually mean it.", "big_text", {"lines": ["I'VE DONE", "HARDER THINGS THAN THIS."], "hl": 1, "top": "YOU'RE HERE IF..."}),

 # L7
 ("Level seven. Nervous anyway.", "level_card", {"n": 7, "name": "NERVOUS ANYWAY"}),
 ("Here's what nobody tells you. Confident people still get nervous. Heart pounding. Hands shaking. Right before the big moment.", "heart_pound", {}),
 ("The difference is what they call it. In one Harvard study, people who said, I am excited, before singing, giving a speech, or doing math, performed better than people who tried to calm down.", "excited_study", {}),
 ("Nerves and excitement feel almost the same in your body. Level seven people just choose the better name.", "same_body", {}),
 ("You'll know you're here if your hands shake, and you raise your hand anyway.", "raise_hand", {}),

 # L8
 ("Level eight. No spotlight.", "level_card", {"n": 8, "name": "NO SPOTLIGHT"}),
 ("At level eight, you realize something that changes everything. Nobody is watching you as closely as you think.", "spotlight", {}),
 ("In a classic study, students walked into a room wearing an embarrassing Barry Manilow T-shirt. They guessed about half the room would notice. In reality, far fewer did.", "tshirt_study", {}),
 ("Everyone else is too busy worrying about their own shirt.", "busy_heads", {}),
 ("Think about the last time someone else tripped, or said something awkward. Do you even remember it? Neither do they.", "remember_trip", {}),
 ("So you dance at the wedding. You ask the dumb question. You trip on the stairs, laugh, and forget about it by lunch.", "free_dance", {}),

 # L9
 ("Level nine. Secure.", "level_card", {"n": 9, "name": "SECURE"}),
 ("At level nine, you can say three words most people can't. I was wrong.", "three_words", {}),
 ("And when they make a mistake, they fix it, instead of defending it for three days.", "fix_not_defend", {}),
 ("You don't need to win every argument. If someone knows more than you, you ask them to teach you.", "ask_teach", {}),
 ("Your confidence isn't built on being right. It's built on knowing you'll be okay, even when you're not.", "foundation", {}),
 ("You'll know you're here if criticism still stings, but it doesn't break you.", "sting_shield", {}),

 # L10
 ("Level ten. Quiet.", "level_card", {"n": 10, "name": "QUIET"}),
 ("And here's the twist. From the outside, level ten looks a lot like level one. Calm. Not talking much.", "one_vs_ten", {"phase": 1}),
 ("But level one is quiet because it's afraid. Level ten is quiet because it has nothing to prove.", "one_vs_ten", {"phase": 2}),
 ("They don't interrupt. They don't brag. They clap when you win, because your win doesn't feel like their loss.", "clap_for_you", {}),
 ("They can sit in silence without rushing to fill it. They can lose a game, and still be good company.", "silence_calm", {}),
 ("That's real confidence. Not louder. Calmer.", "big_text", {"lines": ["NOT LOUDER.", "CALMER."], "hl": 1}),

 # QUIZ
 ("Quick test. At a party, someone says your idea is wrong, in front of everyone. A, you go silent for the rest of the night. B, you argue until you win. C, you ask what they mean, and maybe learn something.", "quiz", {"lines": ["A · Go silent all night", "B · Argue until you win", "C · Ask what they mean"]}),
 ("A is level one. B is level four. C is level nine. Be honest. Which one did you pick?", "quiz_answer", {}),

 # OUTRO
 ("So, which level are you on? Hiding at one? Borrowing at three? Doubting at five?", "stairs", {"mode": "outro"}),
 ("If you're low on the ladder, here's the good news. Confidence isn't a personality you're born with. It's a pile of proof you build, one small win at a time.", "stairs", {"mode": "next"}),
 ("Comment your level below. And subscribe, because every day, we decode a new part of the human mind.", "subscribe", {"msg": "I'm on level ___"}),
]
