TITLE = "Narcissist vs Psychopath: Who Is More Dangerous?"
# (spoken text, scene, args)
BEATS = [
 # HOOK
 ("It's Monday morning. Your new coworker brings donuts, learns everyone's name, and tells you a funny story about his last job.", "office_donuts", {}),
 ("By Friday, two people at your office are dangerous. One needs you to clap. The other doesn't need you at all.", "two_desks", {}),
 ("One of them is a narcissist. The other is a psychopath. And from the outside, they can look exactly the same.", "same_outside", {}),
 ("Here's what most people get wrong. They're not the same monster with two names. They're two different machines, running on two different fuels.", "big_text", {"lines": ["NOT THE SAME MONSTER.", "TWO DIFFERENT MACHINES."], "hl": 1}),
 ("So today, they go head to head. Eight rounds. And at the end, we answer the real question. Who is more dangerous?", "rounds_board", {"mode": "reveal"}),
 ("And round eight is where most people pick the wrong one.", "rounds_board", {"mode": "question"}),
 ("One quick rule first. These are real conditions, and only a trained professional can diagnose anyone. This video is about patterns, not labels for your ex.", "pro_only", {}),

 # R1 FUEL
 ("Round one. The fuel.", "round_card", {"n": 1, "title": "THE FUEL"}),
 ("A narcissist runs on attention. Doctors list nine signs of narcissistic personality disorder. Three of the biggest are a grandiose sense of self-importance, a need for admiration, and a lack of empathy.", "narc_signs", {}),
 ("Think of it like a phone at two percent battery. Praise is the charger. Without it, they start to panic.", "praise_battery", {}),
 ("A psychopath runs on something else. On Robert Hare's psychopathy checklist, one item is a need for stimulation, and getting bored easily.", "boredom_meter", {}),
 ("You see it in small things. The narcissist checks who liked their post. The psychopath is already bored of the party, and looking for something riskier.", "likes_vs_risk", {}),
 ("So the narcissist wants you to watch. The psychopath just wants something to happen.", "watch_vs_happen", {}),
 ("You'll know you've met the first one if every conversation somehow ends up being about them.", "convo_arrows", {}),

 # R2 SELF IMAGE
 ("Round two. The mirror.", "round_card", {"n": 2, "title": "THE MIRROR"}),
 ("Both of them think they're better than you. Grandiose self-worth is on the narcissist's list, and it's also on the psychopath's checklist.", "both_crowns", {}),
 ("But here's the difference. The narcissist's crown is made of glass. Doctors list fragile self-esteem, and being very sensitive to criticism.", "glass_crown", {}),
 ("The psychopath's crown is made of stone. They don't need you to believe in them. They already do.", "stone_crown", {}),
 ("You'll know it's the glass crown if one small joke about them ruins their whole night.", "big_text", {"lines": ["ONE SMALL JOKE.", "THE WHOLE NIGHT IS RUINED."], "hl": 1, "top": "YOU'LL KNOW IT'S GLASS IF..."}),

 # R3 THE QUESTION
 ("Round three. The honest question.", "round_card", {"n": 3, "title": "THE HONEST QUESTION"}),
 ("In 2014, researchers at Ohio State tested a strange idea. What if you just asked people? To what extent do you agree with this statement. I am a narcissist.", "one_question", {}),
 ("Across eleven experiments, with more than two thousand two hundred people, that one question did a surprisingly good job of spotting narcissism.", "experiments_grid", {}),
 ("Why would anyone admit it? Because, as one researcher put it, narcissists are almost proud of it. They don't see it as a negative quality.", "proud_hand", {}),
 ("You'll know you're talking to this one if they call themselves brutally honest, and the brutal part is always about you.", "honest_bubble", {}),
 ("A psychopath is a different story. Lying is literally on the checklist. Pathological lying. Conning. Superficial charm. So asking them is like asking a magician how the trick works.", "magician", {}),

 # R4 TRIGGER
 ("Round four. The trigger.", "round_card", {"n": 4, "title": "THE TRIGGER"}),
 ("In 2010, psychologists Daniel Jones and Delroy Paulhus put both types to the test. Students wrote an essay, then played a reaction game where they could blast a partner with loud white noise.", "noise_game", {}),
 ("Some students got their essay back with a brutal note. This is the worst essay I have ever read.", "essay_note", {}),
 ("After that insult, the more narcissistic the student, the harder they tended to blast their partner.", "blast_meter", {"who": "narc"}),
 ("But psychopathy was set off by something else. Getting blasted with noise first. A physical hit.", "blast_meter", {"who": "psy"}),
 ("So hurt a narcissist's pride, and you've made an enemy. Get in a psychopath's way, and you've become a target.", "pride_vs_way", {}),
 ("Most people stop here and think they've got it. But the next rounds are where these two really split apart.", "rounds_board", {"mode": "highlight", "at": 4}),

 # R5 EMPATHY
 ("Round five. Empathy.", "round_card", {"n": 5, "title": "EMPATHY"}),
 ("In a 2014 study, Erica Hepper and her team showed people a video of a woman describing abuse in her relationship.", "video_screen", {}),
 ("People high in narcissism felt less concern for her, and even their heart rate stayed lower.", "heart_rate", {"phase": 1}),
 ("Then came the twist. When they were told, imagine how she feels, the gap closed. Their empathy and heart rate rose to normal levels.", "heart_rate", {"phase": 2}),
 ("So the narcissist's empathy may be more like a switch that's turned off, than a wire that's missing. Researchers still debate how far that goes.", "switch_wire", {}),
 ("You've seen this. You tell them your dog died, and they say, that reminds me of when my car broke down. They can care. They just rarely start there.", "dog_car", {}),
 ("The psychopath's checklist reads colder. Callous, lack of empathy. Shallow emotions. No remorse or guilt.", "cold_checklist", {}),

 # R6 MASK
 ("Round six. The mask.", "round_card", {"n": 6, "title": "THE MASK"}),
 ("The narcissist's mask is built for an audience. The big car, the perfect photos, the story where they always win.", "stage_mask", {}),
 ("And when the audience walks away, the mask cracks. Doctors describe anger, or even rage, when they feel criticized or rejected.", "mask_crack", {}),
 ("The psychopath's mask is built for a target. The charm is a tool. They're friendly to whoever has what they want, and only for as long as they need it.", "charm_tool", {}),
 ("You'll know you've met that mask if someone was your best friend for a month, and a total stranger the moment you stopped being useful.", "big_text", {"lines": ["YOUR BEST FRIEND FOR A MONTH.", "A STRANGER THE NEXT."], "hl": 1, "top": "YOU'LL KNOW THIS MASK IF..."}),

 # R7 HOW COMMON
 ("Round seven. How many are out there?", "round_card", {"n": 7, "title": "HOW MANY?"}),
 ("Experts aren't sure how common narcissistic personality disorder is. In the United States, estimates run from about half a percent to five percent of people.", "people_grid", {"mode": "narc"}),
 ("For psychopathy, a 2021 review put it at about one point two percent of adults, when measured with Hare's checklist.", "people_grid", {"mode": "psy"}),
 ("But in prisons, the numbers jump. Often somewhere between ten and thirty five percent.", "prison_bars", {}),
 ("And the psychopathy checklist itself includes things like early behavior problems and criminal versatility. That's no accident. Psychopathy shows up far more where serious harm has already happened.", "harm_link", {}),

 # R8 DANGER
 ("And remember, most people with some of these traits never hurt anyone seriously. Traits come in degrees, like a dial.", "trait_slider", {}),
 ("Round eight. Who is more dangerous?", "round_card", {"n": 8, "title": "WHO IS MORE DANGEROUS?"}),
 ("Most people say the narcissist, because they've lived with one. The boss who takes credit. The partner who makes every fight your fault.", "narc_everyday", {}),
 ("And they have a point. The narcissist's damage is usually slow, everyday, and personal.", "slow_drip", {}),
 ("But the psychopath is the one who can hurt you without needing a reason. No insult required. No guilt afterward.", "no_reason", {}),
 ("So here's a fair way to put it. The narcissist is more dangerous to your self-esteem. The psychopath is more dangerous to your safety.", "verdict", {}),
 ("A narcissist needs you to stay. A psychopath only needs you until they don't.", "big_text", {"lines": ["ONE NEEDS YOU TO STAY.", "ONE NEEDS YOU UNTIL THEY DON'T."], "hl": 1}),

 # QUIZ
 ("Quick test. Your friend posts a photo. One comment says, nice, but you look tired. He deletes it, sulks for two days, and tells everyone he's being bullied. Narcissist or psychopath?", "quiz", {"lines": ["One mild comment", "Two days of sulking", "\"I'm being bullied\""]}),
 ("The narcissist pattern. The glass crown cracked, and the ego took the hit.", "quiz_answer", {"ans": "NARCISSIST", "why": "THE GLASS CROWN CRACKED"}),
 ("One more. A coworker charms the whole team, borrows money from three people, and quits without paying anyone back. No apology. No stress. Which one?", "quiz", {"lines": ["Charms the whole team", "Borrows from three people", "Leaves. No guilt."]}),
 ("The psychopath pattern. Charm as a tool, and no remorse afterward.", "quiz_answer", {"ans": "PSYCHOPATH", "why": "CHARM AS A TOOL. NO REMORSE."}),

 # OUTRO
 ("Remember, real life is messier than a scoreboard. Traits come in degrees, and only a professional can diagnose anyone. But knowing the pattern helps you protect yourself.", "final_score", {}),
 ("If someone in your life makes you feel unsafe, talk to someone you trust, or a professional.", "help_card", {}),
 ("So, which one have you met? Comment narcissist or psychopath. And subscribe, because every day, we decode a new part of the human mind.", "subscribe", {"msg": "I've met a ___"}),
]
