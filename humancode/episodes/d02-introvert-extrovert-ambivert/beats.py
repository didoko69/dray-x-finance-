TITLE = "Introvert vs Extrovert vs Ambivert: Which One Are You?"
# (spoken text, scene, args)
BEATS = [
 # HOOK
 ("It's Friday night. Your phone lights up. Party at eight. Everyone's going.", "phone_invite", {}),
 ("Part of you wants to go. The other part is already in pajamas, praying it gets canceled.", "split_mind", {}),
 ("Then you go, and you actually have a great time. But on Sunday, you don't want to see a single human being.", "weekend_battery", {}),
 ("So which one are you? Introvert? Extrovert? Here's the truth. You're not weird, and you're not broken. You're not in a box. You're on a dial.", "big_text", {"lines": ["NOT IN A BOX.", "ON A DIAL."], "hl": 1}),
 ("Today, we put all three personalities head to head. The introvert, the extrovert, and the one most people forget, the ambivert.", "three_intro", {}),
 ("Seven rounds. By the end, you'll know exactly which one you are. And round seven might change how you see yourself.", "rounds_preview", {}),
 ("But first, where do these words even come from? More than a hundred years ago, the Swiss psychiatrist Carl Jung made them famous.", "jung_book", {}),
 ("Introvert means turned inward. Extrovert means turned outward. And today, most psychologists don't see two teams. They see one long scale, and most people land somewhere in the middle.", "dial_scale", {"mode": "middle"}),

 # ROUND 1
 ("Round one. Energy.", "round_card", {"n": 1, "title": "ENERGY"}),
 ("Think of a phone battery. For an extrovert, people are the charger. A loud dinner. A packed room. They walk out with more energy than they walked in with.", "battery_people", {"who": "E"}),
 ("For an introvert, people drain the battery. Even people they love. After a long day of talking, they need quiet time alone to charge back up.", "battery_people", {"who": "I"}),
 ("And the ambivert? It depends on the day. Some nights, a party charges them up. Other nights, the exact same party empties them.", "battery_people", {"who": "A"}),
 ("You'll know you're an introvert if you've ever sat in your parked car for five extra minutes, before walking into your own house.", "car_pause", {}),
 ("You'll know you're an extrovert if a weekend alone makes you restless by Saturday afternoon.", "restless", {}),

 # ROUND 2
 ("Round two. The brain.", "round_card", {"n": 2, "title": "THE BRAIN"}),
 ("One famous theory, from the psychologist Hans Eysenck, says the difference starts with how switched on your brain already is.", "brain_arousal", {}),
 ("Introverts may start with a busier, more alert brain. So a quiet room feels just right, and a loud one quickly feels like too much.", "volume_knob", {"who": "I"}),
 ("Extroverts may start lower. So they go looking for noise, people, and action, to turn the volume up to a level that feels good.", "volume_knob", {"who": "E"}),
 ("If that theory is right, an introvert can love a concert, and still need the next morning in total silence. They enjoyed it. Their brain just ran hot.", "concert_morning", {}),
 ("And there's a strange experiment from the nineteen sixties. Researchers put lemon juice on people's tongues, and measured how much saliva they made.", "lemon", {"phase": 1}),
 ("In those tests, introverts produced about fifty percent more saliva than extroverts. Their bodies simply reacted more strongly to the same lemon.", "lemon", {"phase": 2}),
 ("They're old studies, and not a perfect test. But the idea stuck. Introverts aren't antisocial. They just feel everything a little louder.", "big_text", {"lines": ["NOT ANTISOCIAL.", "JUST LOUDER INSIDE."], "hl": 1}),

 # ROUND 3
 ("Round three. The shy myth.", "round_card", {"n": 3, "title": "THE SHY MYTH"}),
 ("Here's the biggest mistake people make. They think introvert means shy. It doesn't.", "big_text", {"lines": ["INTROVERT", "DOES NOT MEAN SHY."], "hl": 1, "strike": -1}),
 ("Shyness is fear. Fear of being judged, of saying the wrong thing. Introversion is a preference. You stay in because you like it, not because you're scared.", "fear_vs_pref", {}),
 ("So you can be a confident introvert, who gives a great speech, then goes home and talks to nobody for the rest of the day.", "speech_home", {}),
 ("And you can be a shy extrovert, who badly wants to be in the middle of the group, but is too nervous to walk over.", "shy_extro", {}),
 ("You'll know you're an introvert, not shy, if you're perfectly relaxed around people, but you'd still rather leave early.", "leave_early", {}),
 ("Most people think the fight ends there. Introverts like quiet. Extroverts like noise. But the next rounds are where the ambivert starts quietly winning.", "scoreboard3", {}),

 # ROUND 4
 ("Round four. Friendship.", "round_card", {"n": 4, "title": "FRIENDSHIP"}),
 ("Extroverts make friends fast. They talk to the stranger in the coffee line, and by Friday, that stranger is in the group chat.", "coffee_line", {}),
 ("Introverts make friends slowly. They'd rather have three deep friends than thirty people who only know their name.", "friend_circles", {}),
 ("Extroverts love the group call with ten people. Introverts love the long talk with one person, at two in the morning.", "group_vs_one", {}),
 ("Ambiverts can do both. They can work the room at a wedding, and still be the one you call when life falls apart.", "ambi_both", {}),
 ("And neither style is better. A wide circle opens doors. A small circle can hold you up when everything else falls down.", "circles_compare", {}),
 ("You'll know you're an ambivert if your friends can't agree on whether you're the quiet one or the loud one.", "friends_argue", {}),

 # ROUND 5
 ("Round five. Work.", "round_card", {"n": 5, "title": "WORK"}),
 ("Most people assume the best salespeople are the loud, charming extroverts. So in twenty thirteen, the psychologist Adam Grant tested it.", "sales_assume", {}),
 ("He studied more than three hundred salespeople over three months. And the winners were not the extroverts.", "sales_chart", {"phase": 1}),
 ("The people in the middle, the ambiverts, brought in about twenty four percent more revenue than introverts, and about thirty two percent more than extroverts.", "sales_chart", {"phase": 2}),
 ("Why? Extroverts can talk too much and push too hard. Introverts can hold back from asking for the sale. Ambiverts know when to talk, and when to listen.", "talk_listen", {}),
 ("So if you're an introvert in a job full of talking, you don't need a new personality. Try one small move from the other side, like asking the question everyone else is afraid to ask.", "one_move", {}),
 ("It's one study, at one company, so don't quit your job over it. But it shows something powerful. The middle isn't boring. It's flexible.", "big_text", {"lines": ["THE MIDDLE ISN'T BORING.", "IT'S FLEXIBLE."], "hl": 1}),

 # ROUND 6
 ("Round six. The act.", "round_card", {"n": 6, "title": "THE ACT"}),
 ("Here's a question. Can an introvert just act like an extrovert, whenever they want?", "mask_switch", {}),
 ("In lab studies at Carleton University, people were asked to act bold, talkative, and outgoing for a short time. Almost everyone enjoyed it, even the introverts.", "lab_act", {}),
 ("But a week long trial in Australia found a cost. Introverts who acted extroverted every day said, looking back, they felt more tired, and less like themselves.", "week_tired", {}),
 ("Think of it like writing with your other hand. You can do it. It just takes more effort, and you feel it later.", "other_hand", {}),
 ("Researchers still debate the details. But the lesson is simple. You can borrow the other side when you need it. You just can't live there forever.", "big_text", {"lines": ["BORROW THE OTHER SIDE.", "DON'T LIVE THERE."], "hl": 1}),
 ("You'll know this is you if you can be the life of the party for three hours, then need three days to recover.", "party_recover", {}),

 # ROUND 7
 ("Round seven. The twist.", "round_card", {"n": 7, "title": "THE TWIST"}),
 ("Remember the dial from the start? You don't sit on one spot. You move.", "dial_scale", {"mode": "move"}),
 ("You're louder with your best friend than with your boss. Quieter on Monday morning than on Friday night.", "day_dial", {}),
 ("That's why so many people take one online test and get introvert, then take another and get extrovert. They're not confused. They're living near the middle.", "test_results", {}),
 ("So the real winner isn't the introvert, the extrovert, or the ambivert. It's the person who knows where they sit on the dial, and plans their life around it.", "big_text", {"lines": ["KNOW YOUR DIAL.", "PLAN AROUND IT."], "hl": 1}),
 ("An introvert who knows this sets an exit time before the party even starts. An extrovert who knows this stops working alone in silence for ten hours straight, and calls a friend.", "plan_life", {}),
 ("So stop asking which one is better. Start asking a better question. What does my battery need today?", "battery_question", {}),

 # QUIZ
 ("Quick test. Someone loves big parties. But after two in a row, they need a whole weekend alone. Which one are they?", "quiz", {"lines": ["Loves big parties", "Drained after two in a row", "Needs a weekend alone"]}),
 ("Most likely an ambivert. They enjoy people, but their battery has a limit.", "quiz_answer", {"ans": "AMBIVERT", "why": "ENJOYS PEOPLE · BATTERY HAS A LIMIT"}),
 ("One more. Someone is calm in meetings and great with people, but always leaves events early to go home and read. Which one?", "quiz", {"lines": ["Calm and great with people", "Always leaves early", "Goes home to read"]}),
 ("An introvert. Not shy, just recharging alone.", "quiz_answer", {"ans": "INTROVERT", "why": "NOT SHY · RECHARGES ALONE"}),

 # OUTRO
 ("So, which one are you? The introvert, charging up in the quiet? The extrovert, charging up in the crowd? Or the ambivert, somewhere in the middle, switching sides when life needs it?", "three_final", {}),
 ("Whichever one you are, it's not a weakness. It's your settings. And once you know your settings, you stop fighting yourself.", "big_text", {"lines": ["NOT A WEAKNESS.", "YOUR SETTINGS."], "hl": 1}),
 ("Comment introvert, extrovert, or ambivert below. And subscribe, because every day, we decode a new part of the human mind.", "subscribe", {"msg": "I'm an ___"}),
]
