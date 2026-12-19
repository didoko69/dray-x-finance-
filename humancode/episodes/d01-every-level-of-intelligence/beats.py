TITLE = "Every Level of Intelligence (IQ 70 to IQ 200)"
BEATS = [
 # HOOK
 ("Two people take the same IQ test. One scores 70. The other scores 140. Ten years later, it's not always the high score who's winning at life.", "compare_cards", {"l": "IQ 70", "r": "IQ 140"}),
 ("Maybe you've seen it yourself. The top student from school, stuck in a job they hate. And the kid who barely passed, now running a business.", "reunion", {}),
 ("Because intelligence isn't one number. It's a staircase. And most people stop climbing much earlier than they think.", "stairs", {"mode": "reveal", "mark": 4}),
 ("Today we climb every level of intelligence, from simply remembering things, to the rare level almost nobody reaches. And level ten has nothing to do with being a genius.", "stairs", {"mode": "question"}),
 # IQ FACTS
 ("First, what is IQ, really? Most tests are built so the average score is 100. About two out of three people score somewhere between 85 and 115.", "bell_curve", {"phase": 1}),
 ("Only around two percent score above 130. And scores far above that are so rare that tests can't measure them reliably. Many famous claims of an IQ of 200 come from old childhood tests that don't work that way anymore.", "bell_curve", {"phase": 2}),
 ("IQ tests also measure only a few things, like patterns, memory, and speed. They can't see creativity, wisdom, or common sense. So let's climb.", "big_text", {"lines": ["IQ IS NOT", "THE WHOLE STORY."], "hl": 1}),
 # L1
 ("Level one. Remembering.", "level_card", {"n": 1, "name": "REMEMBERING"}),
 ("At level one, you can remember facts. Dates, names, formulas. You can repeat what the teacher said, word for word.", "facts_in", {"items": ["1492", "E = mc²", "Paris", "H₂O", "7 × 8 = 56"]}),
 ("It feels like intelligence, and at school it's often graded like intelligence. But the phone in your pocket can do it faster.", "phone_memory", {}),
 ("You're here if you can pass the exam, but forget almost everything a week later.", "big_text", {"lines": ["PASS THE EXAM.", "FORGET IT IN A WEEK."], "hl": 1, "top": "YOU'RE HERE IF..."}),
 ("And there's nothing wrong with level one. Every other level is built on it. You can't think about something you can't remember. It's just not where intelligence ends.", "big_text", {"lines": ["MEMORY IS THE FLOOR,", "NOT THE CEILING."], "hl": 1}),
 # L2
 ("Level two. Understanding.", "level_card", {"n": 2, "name": "UNDERSTANDING"}),
 ("Level two is understanding. Not just knowing that something is true, but knowing why it's true.", "why_chain", {}),
 ("Here's a simple test. Can you explain it to a twelve year old? If you can't explain it simply, you probably don't understand it yet.", "explain_kid", {}),
 ("Level two people also learn faster, because new ideas connect to old ones, like hooks on a wall. Every new fact has somewhere to hang.", "hooks_wall", {}),
 # L3
 ("Level three. Applying.", "level_card", {"n": 3, "name": "APPLYING"}),
 ("At level three, you can use what you know in a new situation. Knowing the rules of football is level one. Playing well in a real match is level three.", "football", {}),
 ("Lots of people know exactly what they should do with money, health, or relationships. Far fewer can apply it on a normal Tuesday.", "big_text", {"lines": ["KNOWING", "IS NOT DOING."], "hl": 1}),
 ("You're here if you can do it in practice, not just in theory. Fix the bike. Calm the argument. Cook without the recipe.", "icon_row", {"items": ["FIX THE BIKE", "CALM THE FIGHT", "COOK WITHOUT A RECIPE"], "top": "YOU'RE HERE IF YOU CAN..."}),
 # L4
 ("Level four. Patterns.", "level_card", {"n": 4, "name": "PATTERNS"}),
 ("Level four is spotting patterns. You notice your friend always cancels after payday. Your mood drops every Sunday night. The same argument keeps coming back.", "pattern_week", {}),
 ("This is close to what many IQ tests actually measure. Puzzles where you find the hidden rule, and predict what comes next.", "matrix", {}),
 ("Patterns protect you. When a deal looks too good to be true, the person who notices before losing money is using level four.", "big_text", {"lines": ["TOO GOOD TO BE TRUE?", "LEVEL FOUR NOTICES."], "hl": 1}),
 ("Most people live somewhere between levels one and four. Smart enough to get by. But the next levels are where thinking becomes a superpower.", "stairs", {"mode": "highlight", "hl": [5, 6, 7], "at": 4}),
 # L5
 ("Level five. Questioning.", "level_card", {"n": 5, "name": "QUESTIONING"}),
 ("At level five, you stop accepting things just because everyone believes them. You start asking, says who? Based on what?", "questioning", {}),
 ("This isn't being negative. It's checking the foundation, before you build a whole house on it.", "foundation", {}),
 ("Ads, headlines, even your own friends are always trying to sell you ideas. Level five is the filter that decides what gets in.", "idea_filter", {}),
 # L6
 ("Level six. Thinking about thinking.", "level_card", {"n": 6, "name": "THINKING ABOUT THINKING"}),
 ("Level six is watching your own mind. Psychologists call it metacognition. In the middle of an argument, you notice, wait. Am I right, or am I just angry?", "meta_mind", {}),
 ("You catch your own mistakes, before anyone else has to point them out.", "self_correct", {}),
 ("Here's a simple way to train it. When you feel strongly about something, ask yourself, what would change my mind? If the honest answer is nothing, that's a feeling, not a thought.", "big_text", {"lines": ["WHAT WOULD", "CHANGE MY MIND?"], "hl": 1}),
 # L7
 ("Level seven. Knowing what you don't know.", "level_card", {"n": 7, "name": "KNOWING WHAT YOU DON'T KNOW"}),
 ("In a famous study from 1999, people who scored lowest on tests of logic and grammar often rated themselves above average. It's called the Dunning Kruger effect.", "dk_chart", {}),
 ("Researchers still debate how strong that effect really is. But the lesson holds. The more you learn, the more you see how much you don't know.", "knowledge_circle", {}),
 ("Level seven people say, I'm not sure, much more often. And that makes them much harder to fool.", "big_text", {"lines": ["\"I'M NOT SURE\"", "IS A SUPERPOWER."], "hl": 1}),
 # L8
 ("Level eight. Thinking in consequences.", "level_card", {"n": 8, "name": "THINKING AHEAD"}),
 ("At level eight, you don't just ask, what happens next? You ask, and then what?", "dominoes", {}),
 ("Buy the expensive car. Feel amazing for a month. Then come the payments. Then the stress. Then the job you can't quit. Level eight sees the whole chain before making the first move.", "chain_steps", {"items": ["NEW CAR", "1 GREAT MONTH", "PAYMENTS", "STRESS", "STUCK IN THE JOB"]}),
 ("Good chess players do this. So do good investors, and good parents. They play the next few moves in their head, before touching anything.", "chess_think", {}),
 # L9
 ("Level nine. Changing your mind.", "level_card", {"n": 9, "name": "CHANGING YOUR MIND"}),
 ("Level nine is the hardest for most people. Changing your mind when the evidence changes, even when it hurts your pride.", "belief_scale", {}),
 ("Most people defend their first opinion like it's family. Level nine people treat opinions like clothes. They wear them, but they can change them.", "clothes", {}),
 ("Here's the paradox. Changing your mind looks weak, but it's what the sharpest people do most. Every time you update a belief, your map of the world gets a little more accurate.", "map_update", {}),
 # L10
 ("Level ten. Making it simple.", "level_card", {"n": 10, "name": "MAKING IT SIMPLE"}),
 ("And here's the twist. The highest level isn't sounding smart. It's making hard things simple, so anyone can understand them.", "untangle", {}),
 ("Great teachers, great leaders, great writers. They take something messy, and hand it to you clean. That's why level ten has nothing to do with being a genius. It's a skill you can practice.", "stairs", {"mode": "top"}),
 ("Try this today. Take one thing you know well, and explain it to someone in three sentences. If they get it, you just practiced level ten.", "three_sentences", {}),
 # GOOD NEWS
 ("And here's some good news. Across the twentieth century, average IQ scores rose by around three points every ten years. It's called the Flynn effect.", "flynn", {}),
 ("Better schooling, better nutrition, and a more complex daily life probably all played a part. Intelligence isn't only something you're born with. A lot of it is how you train your mind.", "brain_gym", {}),
 ("So if you remember one thing from this video, make it this. Your level is not fixed. It's a habit of thinking, and habits can be built.", "big_text", {"lines": ["YOUR LEVEL", "IS NOT FIXED."], "hl": 1}),
 # QUIZ
 ("Quick test. Someone reads ten books about money, but still has no savings. Which level are they stuck on?", "quiz_lvl", {"lines": ["Read 10 money books", "Knows all the rules", "Still has no savings"]}),
 ("Level three. They know it, but they don't apply it.", "quiz_lvl_answer", {"n": 3, "name": "APPLYING", "why": "KNOWS IT · DOESN'T APPLY IT"}),
 ("One more. Someone hears a shocking rumor, checks three different sources, and finds out it was false, before sharing it with anyone. Which level?", "quiz_lvl", {"lines": ["Hears a shocking rumor", "Checks 3 sources", "Doesn't share it"]}),
 ("Level five. They questioned it before believing it.", "quiz_lvl_answer", {"n": 5, "name": "QUESTIONING", "why": "CHECKED BEFORE BELIEVING"}),
 # OUTRO
 ("So, which level are you on right now? Maybe one, remembering everything. Maybe six, catching your own mind in the act. Or maybe you're on your way to ten.", "stairs", {"mode": "outro"}),
 ("Comment your level below. And subscribe, because every day, we decode a new part of the human mind.", "subscribe", {"msg": "I'm on level ___"}),
]
