# (spoken text, scene, args)
BEATS = [
 # HOOK
 ("It's 2 AM. You promised yourself you'd sleep early tonight.", "night_scroll", {"clock": "2:00 AM"}),
 ("Tomorrow you're waking up at five. Gym. Study. No phone. A brand new you.", "promise", {"items": ["Wake up at 5 AM", "Gym", "Study", "No phone"]}),
 ("And tomorrow night, you'll be right back here, scrolling, making the same promise again.", "night_scroll", {"clock": "2:17 AM", "label": "THE NEXT NIGHT", "sad": True}),
 ("Here's the truth nobody tells you. You're not lazy. You're just stuck on the wrong level.", "big_text", {"lines": ["YOU'RE NOT LAZY.", "YOU'RE STUCK."], "hl": 1}),
 ("Because discipline has ten levels. And most people never get past level three.", "stairs", {"mode": "reveal", "mark": 3}),
 ("By the end of this video, you'll know exactly which level you're on, and what moves you to the next one. And level ten is not what you think.", "stairs", {"mode": "question"}),
 ("So let's start at the very bottom.", "stairs", {"mode": "bottom"}),

 # LEVEL 1
 ("Level one. Reaction.", "level_card", {"n": 1}),
 ("At this level, you don't really make choices. Life happens to you, and you react.", "notifications", {}),
 ("Your phone buzzes, you pick it up. You feel bored, you open an app. You feel tired, you skip the plan.", "trigger_chain", {"pairs": [["BUZZ", "Pick up phone"], ["BORED", "Open an app"], ["TIRED", "Skip the plan"]]}),
 ("Your brain is chasing the fastest reward it can find. And today, the fastest reward is always in your pocket.", "dopamine", {}),
 ("And it's not that you're weak. Apps, snacks, and videos are built by teams of experts to grab your attention. At level one, you're playing against professionals, with no plan.", "versus", {}),
 ("You'll know you're here if you check your phone before you even get out of bed.", "night_scroll", {"clock": "7:02 AM", "day": True, "label": "YOU'RE HERE IF..."}),

 # LEVEL 2
 ("Level two. Intention.", "level_card", {"n": 2}),
 ("Here, you finally see the problem. So you make plans. You write goals. You download the habit app.", "notebook", {"items": ["Read 20 pages", "Run 3 km", "Sleep by 11", "Save money"]}),
 ("Then tomorrow comes, and nothing changes.", "calendar_nothing", {}),
 ("It's like reading every review of a gym, and never walking through the door.", "gym_door", {}),
 ("Here's the trap. Your brain rewards you just for planning. Writing the goal feels almost as good as doing it. So you feel progress, without making any.", "fake_progress", {}),
 ("You'll know you're here if you have more plans than results.", "big_text", {"lines": ["MORE PLANS", "THAN RESULTS."], "hl": 0, "top": "YOU'RE HERE IF..."}),

 # LEVEL 3
 ("Level three. Bursts.", "level_card", {"n": 3}),
 ("At level three, you actually start. A breakup. A bad photo. A new year. And suddenly, you're unstoppable.", "burst_triggers", {"items": ["BREAKUP", "BAD PHOTO", "NEW YEAR"]}),
 ("Up at five. Gym every day. Room spotless. For one week, you're a different person.", "gym_week", {}),
 ("Then the motivation fades, and so does everything else.", "battery", {"label": "MOTIVATION"}),
 ("Because motivation is an emotion, and emotions don't last. Building your life on motivation is like building a house on the weather.", "weather_house", {}),
 ("And because it only lasted a week, you start believing you're just not a consistent person. But you were never the problem. You were using the wrong fuel.", "fuel_gauge", {}),
 ("Motivation is great for starting. It's terrible for continuing.", "big_text", {"lines": ["GREAT FOR STARTING.", "TERRIBLE FOR CONTINUING."], "hl": 1}),

 # LEVEL 4
 ("Level four. Rules.", "level_card", {"n": 4}),
 ("At level four, you stop asking how you feel, and start following rules. No phone after ten. Gym on Monday, Wednesday, Friday. No sugar on weekdays.", "rules_board", {"items": ["No phone after 10 PM", "Gym: Mon / Wed / Fri", "No sugar on weekdays"]}),
 ("The rule decides, so you don't have to. And that matters, because every decision you make burns mental energy.", "decision_fatigue", {}),
 ("But one slice of cake on a Tuesday, and you think, the day is ruined, and throw the whole system away.", "cake_break", {}),
 ("Still, rules are like guardrails on a mountain road. You don't think about them, until the moment they save you.", "guardrail", {}),
 ("You'll know you're here if one bad day can wipe out a good week.", "big_text", {"lines": ["ONE BAD DAY", "WIPES OUT A GOOD WEEK."], "hl": 1, "top": "YOU'RE HERE IF..."}),
 ("Most people stop somewhere around here. But the next three levels are where your life quietly starts to change.", "stairs", {"mode": "highlight", "hl": [5, 6, 7], "at": 4}),

 # LEVEL 5
 ("Level five. Routine.", "level_card", {"n": 5}),
 ("At level five, your rules turn into routines. You don't decide to brush your teeth in the morning. You just do it.", "routine_loop", {"items": ["ALARM", "BRUSH", "WATER", "DESK"]}),
 ("Now the same thing starts happening with harder things. You wake up, and you're at your desk before you've even thought about it.", "desk_auto", {}),
 ("Think about the drive to a place you go every day. You arrive, and you barely remember the trip. That's what level five feels like, with hard work.", "autopilot_road", {}),
 ("Habits can take a few weeks to a few months to form. But once they do, the work stays the same, and the effort drops.", "habit_bars", {}),
 ("No big moment. Just a hundred small ones you barely notice.", "hundred_dots", {}),

 # LEVEL 6
 ("Level six. Delay.", "level_card", {"n": 6}),
 ("At level six, you can choose something better later, over something good now. You skip the party, because the exam matters more. You save the money, instead of spending it.", "two_choices", {}),
 ("In the famous marshmallow studies, kids could eat one treat now, or get two if they waited.", "marshmallow", {"phase": 1}),
 ("And later research found something surprising. Kids waited longer when they trusted the reward would really come.", "marshmallow", {"phase": 2}),
 ("That's the secret of level six. You can wait, because you've seen your effort pay off before.", "seed_tree", {}),
 ("Here's a test. Sit with boredom for ten minutes today, without touching your phone. It's harder than it sounds. And that's exactly the muscle level six is built on.", "boredom_timer", {}),

 # LEVEL 7
 ("Level seven. Identity.", "level_card", {"n": 7}),
 ("This is where discipline stops being something you do, and becomes something you are.", "big_text", {"lines": ["SOMETHING YOU DO", "SOMETHING YOU ARE."], "hl": 1, "strike": 0}),
 ("At lower levels, you say, I'm trying to go to the gym. At level seven, you say, I'm someone who trains.", "mirror", {}),
 ("Every time you keep a promise to yourself, you cast a vote for who you are. Enough votes, and that identity becomes yours.", "votes", {}),
 ("Skipping doesn't feel like a break from the plan anymore. It feels like betraying yourself. So the question is no longer, do I feel like it? It's, what would someone like me do?", "question_swap", {}),

 # LEVEL 8
 ("Level eight. Environment. And this is where it gets strange.", "level_card", {"n": 8}),
 ("Because at level eight, you stop relying on discipline at all.", "big_text", {"lines": ["YOU STOP RELYING", "ON DISCIPLINE."], "hl": 1}),
 ("No junk food in the house, so there's nothing to resist. Phone in another room while you work. Gym clothes waiting next to your bed.", "environment_room", {}),
 ("Studies suggest the most disciplined people aren't better at resisting temptation. They just face less of it.", "temptation_compare", {}),
 ("And it works with people too. Spend time with people who already live the way you want, and their normal slowly becomes your normal.", "friends_group", {}),
 ("Willpower was never meant to carry your whole life. Your surroundings can carry a lot of it for you.", "big_text", {"lines": ["LET YOUR SURROUNDINGS", "CARRY THE WEIGHT."], "hl": 1}),

 # LEVEL 9
 ("Level nine. Detachment.", "level_card", {"n": 9}),
 ("At level nine, you do the work whether anyone notices or not.", "no_one_watching", {}),
 ("Most people quit because results come too slowly. A month of effort, no change, so they decide it isn't working.", "results_graph", {"phase": 1}),
 ("But results often arrive late, and all at once.", "results_graph", {"phase": 2}),
 ("It's like a seed underground. For weeks, nothing shows. But the whole time, the roots are growing.", "roots", {}),
 ("Criticism doesn't shake them much. Praise doesn't inflate them much. They just keep going.", "calm_shield", {}),

 # LEVEL 10
 ("Level ten. Effortless.", "level_card", {"n": 10}),
 ("And here's the twist. At level ten, discipline doesn't feel like discipline anymore.", "stairs", {"mode": "top"}),
 ("Their habits, identity, and environment all point the same way. So there's no war inside them. Doing the right thing just feels natural.", "aligned_arrows", {}),
 ("Psychologists call it flow. You're so locked in that time disappears.", "flow", {}),
 ("Think about the people you admire most. They don't look like they're forcing anything. That's level ten. Not more effort. Less conflict.", "big_text", {"lines": ["NOT MORE EFFORT.", "LESS CONFLICT."], "hl": 1}),
 ("But level ten isn't perfection. They still have bad days. The difference is, one bad day doesn't pull them back down the stairs. They just show up again the next morning.", "stairs", {"mode": "slip"}),

 # OUTRO
 ("So, which level are you on? Maybe you're at level one, reacting to everything. Maybe you're at three, living in bursts. Or maybe you're at five, building routines one day at a time.", "stairs", {"mode": "outro"}),
 ("Wherever you are, it's not who you are. It's just your current step. You don't need to jump to level ten. You just need the next step.", "stairs", {"mode": "next"}),
 ("Comment your level below. And subscribe, because every day, we decode a new part of the human mind.", "subscribe", {}),
]
