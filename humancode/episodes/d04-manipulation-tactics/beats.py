TITLE = "Every Manipulation Tactic Explained (They're Controlling You)"
# (spoken text, scene, args)
BEATS = [
 # HOOK
 ("It's 11 PM. You open an app to buy one thing. Twenty minutes later, there are six things in your cart.", "cart_night", {}),
 ("A timer said the deal ends in ten minutes. A little banner said, only two left. And a voice in your head said, buy it now.", "timer_banner", {}),
 ("You think you made that choice. But someone planned that moment for you, weeks ago, in a meeting.", "meeting_room", {}),
 ("Here's what nobody tells you. You're not weak. You're not stupid. You're being played, by tactics that work on almost everyone.", "big_text", {"lines": ["YOU'RE NOT WEAK.", "YOU'RE BEING PLAYED."], "hl": 1}),
 ("Today we go through ten of them. From the harmless tricks in a store, to the ones that can take over a relationship.", "tactic_ladder", {"mode": "reveal"}),
 ("Most people only ever spot the first few. And level ten is the one that makes you believe the problem is you.", "tactic_ladder", {"mode": "question"}),

 # L1 FREE GIFT
 ("Level one. The free gift.", "level_card", {"n": 1, "name": "THE FREE GIFT"}),
 ("You walk through a mall. Someone hands you a free sample. You didn't ask for it. But now you feel a small pull to buy something.", "free_sample", {}),
 ("That pull has a name. Reciprocity. When someone gives you something, you feel like you owe them something back.", "owe_scale", {}),
 ("Survey researchers know this well. Put a small gift in the envelope with a questionnaire, and the response rate can jump by close to twenty percentage points.", "mail_survey", {}),
 ("Reciprocity isn't bad. It holds friendships together. It only becomes a tactic when the gift is bait.", "gift_hook", {}),
 ("You'll know this one if you've ever bought something just because the seller was really nice to you.", "big_text", {"lines": ["YOU PAID", "FOR THE NICENESS."], "hl": 1, "top": "YOU'LL KNOW THIS ONE IF..."}),

 # L2 FOOT IN THE DOOR
 ("Level two. The small yes.", "level_card", {"n": 2, "name": "THE SMALL YES"}),
 ("In 1966, two psychologists, Jonathan Freedman and Scott Fraser, went door to door in California with a strange request.", "door_to_door", {}),
 ("Would you put a huge, ugly sign in your front yard that says, drive carefully? Most people said no. Only about seventeen percent agreed.", "yard_sign", {"phase": 1}),
 ("But some homeowners had been asked a tiny favor first. Display a small sign that said, be a safe driver. Almost all of them said yes.", "small_sign", {}),
 ("About two weeks later, those same people got the huge sign request. This time, seventy six percent said yes.", "yard_sign", {"phase": 2}),
 ("One small yes changed how they saw themselves. I'm the kind of person who supports this. That's called the foot in the door.", "self_image", {}),
 ("You'll know this one if someone asked to borrow ten dollars, then fifty, then your car.", "escalating_asks", {}),

 # L3 DOOR IN THE FACE
 ("Level three. The big no.", "level_card", {"n": 3, "name": "THE BIG NO"}),
 ("Level three flips the trick. First, ask for something so big, you're sure to say no.", "huge_ask", {}),
 ("In 1975, Robert Cialdini's team stopped students and asked, would you counsel young offenders, two hours a week, for two years?", "campus_ask", {"phase": 1}),
 ("Nobody said yes. Then came the real request. Would you take a group of them to the zoo, just once, for two hours?", "campus_ask", {"phase": 2}),
 ("When the zoo trip was asked on its own, about seventeen percent agreed. After the big no, it was fifty percent. About three times as many.", "zoo_bars", {}),
 ("They backed down, so people felt they should back down too. It's called the door in the face.", "seesaw", {}),
 ("You'll know this one if a seller showed you the most expensive option first, and the second one suddenly looked reasonable.", "price_ladder", {}),

 # L4 LOW BALL
 ("Level four. The low ball.", "level_card", {"n": 4, "name": "THE LOW BALL"}),
 ("You agree to a deal. And only after you've said yes, the deal gets worse.", "deal_worse", {}),
 ("In another study by Cialdini's team, students agreed to take part in an experiment. Only after they said yes were they told, it starts at seven in the morning.", "alarm_7am", {}),
 ("Ninety five percent of the students who had agreed still showed up. Students told about the early start up front rarely agreed at all.", "showed_up", {}),
 ("Once you've said yes, backing out feels like breaking a promise. Even when the other person is the one who changed the deal.", "handshake_crack", {}),
 ("You'll know this one if a cheap flight turned expensive, one extra fee at a time.", "fees_stack", {}),
 ("Most people can spot these four. They're just sales tricks. But the next levels don't want your money. They want your obedience, and then your trust.", "tactic_ladder", {"mode": "highlight", "at": 4}),

 # L5 COUNTDOWN
 ("Level five. The countdown.", "level_card", {"n": 5, "name": "THE COUNTDOWN"}),
 ("Only two left. Sale ends at midnight. Twelve people are looking at this right now.", "urgency_banners", {}),
 ("Scarcity works because your brain treats rare things as valuable. And it really hates missing out.", "rare_gem", {}),
 ("But the timer has a second job. It stops you from thinking. A manipulator wants you fast, because slow is where you notice.", "fast_slow", {}),
 ("You'll know this one if the first thing you felt after buying something was, wait, did I even need that?", "regret_bag", {}),

 # L6 AUTHORITY
 ("Level six. The uniform.", "level_card", {"n": 6, "name": "THE UNIFORM"}),
 ("In the early 1960s, Stanley Milgram at Yale asked ordinary men to give electric shocks to a stranger, every time he got an answer wrong.", "milgram", {"phase": 1}),
 ("The shocks weren't real. The stranger was an actor. But the volunteers didn't know that.", "milgram", {"phase": 2}),
 ("As the voltage went up, the man in the other room cried out in pain. And a calm man in a gray lab coat said, please continue. The experiment requires that you continue.", "lab_coat", {}),
 ("Before the study, Yale students predicted that only around one percent would go all the way. In the first study, sixty five percent went to the last switch. Four hundred and fifty volts.", "predict_vs_real", {}),
 ("They weren't monsters. They were obeying a title, a coat, and a calm voice.", "title_coat_voice", {}),
 ("You'll know this one if you've ever done something that felt wrong, just because someone official told you to.", "big_text", {"lines": ["IT FELT WRONG.", "THEY SOUNDED OFFICIAL."], "hl": 1, "top": "YOU'LL KNOW THIS ONE IF..."}),

 # L7 LOVE BOMB
 ("Level seven. The love bomb. And this is where it gets personal.", "level_card", {"n": 7, "name": "THE LOVE BOMB"}),
 ("You just met someone. Two weeks in, they say you're their soulmate. Hundreds of messages. Gifts. Big plans for your future together.", "love_bomb_phone", {}),
 ("Psychologists describe love bombing as early intimacy, sharing too much too soon, and a strong bond built far too fast.", "fast_bond", {}),
 ("In a 2023 study of sixty five people who said a partner had gaslit them, most said the relationship started exactly like this.", "study_dots", {}),
 ("Real love grows over time. A love bomb arrives fully built. You'll know this one if it felt like a movie, before you even knew their middle name.", "grow_vs_built", {}),

 # L8 HOT AND COLD
 ("Level eight. Hot and cold.", "level_card", {"n": 8, "name": "HOT AND COLD"}),
 ("Then the warmth switches off. One day they adore you. The next day, they're distant or angry, and you don't know why.", "hot_cold", {}),
 ("Sometimes they go completely silent. No calls. No texts. The researchers described this cold shoulder as a power play.", "silent_phone", {}),
 ("And here's the trap. When the warmth comes back, it feels even better than before. So you start working harder and harder to earn it back.", "chase_sun", {}),
 ("You'll know this one if you spend more time managing their mood than living your own life.", "mood_meter", {}),

 # L9 ISLAND
 ("Level nine. The island.", "level_card", {"n": 9, "name": "THE ISLAND"}),
 ("Slowly, they start talking about your people. Your best friend is jealous of you. Your family doesn't get you. Only I really understand you.", "badmouth", {}),
 ("People in that same study described partners who bad-mouthed their friends and family, over and over.", "friends_fade", {}),
 ("Because every friend they push away is one less person who might say, hey, this isn't normal.", "island", {}),
 ("You'll know this one if you've stopped telling your friends about your relationship, because you already know what they'd say.", "big_text", {"lines": ["YOU STOPPED TELLING", "YOUR FRIENDS."], "hl": 1, "top": "YOU'LL KNOW THIS ONE IF..."}),

 # L10 GASLIGHT
 ("Level ten. The gaslight.", "level_card", {"n": 10, "name": "THE GASLIGHT"}),
 ("The name comes from an old play and film called Gaslight, where a husband slowly makes his wife believe she's losing her mind.", "gas_lamp", {}),
 ("That never happened. You're too sensitive. You're crazy. You always remember things wrong.", "denial_bubbles", {}),
 ("Gaslighting is manipulation that makes you doubt your own sense of reality. And when you push back, the story flips. Suddenly, you're the one hurting them.", "story_flip", {}),
 ("Psychologists have a name for that flip. DARVO. Deny, attack, and reverse victim and offender.", "darvo", {}),
 ("And this is why level ten is the worst. Every other tactic makes you do something. This one makes you stop trusting yourself.", "big_text", {"lines": ["IT MAKES YOU STOP", "TRUSTING YOURSELF."], "hl": 1}),
 ("If any of this sounds like your relationship, talk to someone you trust, or a professional. Write down what happened, with dates. Your memory deserves a witness.", "help_card", {}),

 # QUIZ
 ("Quick test. A friend asks you to check one paragraph of their essay. Next week, the whole essay. Then, can you just write it for me? Which tactic is that?", "quiz", {"lines": ["Check one paragraph", "Then the whole essay", "\"Just write it for me?\""]}),
 ("The small yes. The foot in the door. Each favor makes the next one feel normal.", "quiz_answer", {"ans": "THE SMALL YES", "why": "EACH YES MAKES THE NEXT ONE EASIER"}),
 ("One more. You agree on a price for a car. You shake hands. Then the manager adds a fee nobody mentioned. Which tactic?", "quiz", {"lines": ["Price agreed", "Hands shaken", "Then a surprise fee"]}),
 ("The low ball. Get the yes first, then change the deal.", "quiz_answer", {"ans": "THE LOW BALL", "why": "YES FIRST. WORSE DEAL LATER."}),

 # OUTRO
 ("So, which one have you seen the most? The small yes? The countdown? Or hot and cold?", "tactic_ladder", {"mode": "outro"}),
 ("Spotting a tactic doesn't make you paranoid. It gives you back the one thing every tactic tries to steal from you. Time to think.", "big_text", {"lines": ["NOT PARANOID.", "TIME TO THINK."], "hl": 1}),
 ("Comment the tactic you've fallen for. And subscribe, because every day, we decode a new part of the human mind.", "subscribe", {"msg": "I fell for ___"}),
]
