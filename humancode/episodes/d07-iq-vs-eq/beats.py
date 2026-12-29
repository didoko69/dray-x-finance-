TITLE = "IQ vs EQ: Which One Actually Wins?"
# (spoken text, scene, args)
BEATS = [
 # HOOK
 ("Two kids sit in the same classroom. One gets every math question right. The other gets every person in the room to like him.", "two_kids", {}),
 ("Fast forward twenty years. Which one would you bet on? Most people pick the first kid. Some pick the second. Both are only half right.", "bet_years", {}),
 ("If you've ever been the smartest person in the room, and still lost the argument, still got passed over, still felt like nobody understood you, you're not unlucky. You're using one kind of smart, for a problem that needed the other.", "big_text", {"lines": ["YOU'RE NOT UNLUCKY.", "YOU'RE USING THE WRONG SMART."], "hl": 1}),
 ("So today, IQ and EQ go head to head. Eight rounds. School, pressure, work, love, and more.", "rounds_board", {"mode": "reveal"}),
 ("And round eight is where those viral quotes about EQ get it completely wrong.", "rounds_board", {"mode": "question"}),

 # R1 FIGHTERS
 ("Round one. Meet the fighters.", "round_card", {"n": 1, "title": "MEET THE FIGHTERS"}),
 ("IQ is the one you know. It's your ability to reason, solve problems, spot patterns, and learn new things fast. It's what an intelligence test tries to measure.", "iq_profile", {}),
 ("EQ is the newer fighter. In 1990, two psychologists, Peter Salovey and John Mayer, described emotional intelligence as a real ability, not just a nice personality.", "salovey_mayer", {}),
 ("They split it into four skills. Noticing emotions. Using them to help you think. Understanding them. And managing them.", "four_branches", {}),
 ("Then in 1995, the psychologist and science writer Daniel Goleman turned it into a bestselling book, and suddenly everyone was talking about EQ.", "goleman_book", {}),
 ("You'll know you lean IQ if you'd rather fix the problem than talk about the feeling. You lean EQ if you notice someone is upset before they say a word.", "lean_test", {}),

 # R2 CLASSROOM
 ("Round two. The classroom.", "round_card", {"n": 2, "title": "THE CLASSROOM"}),
 ("In England, researchers followed more than seventy thousand children. They measured intelligence at age eleven, then looked at their big national exams at sixteen.", "deary_kids", {}),
 ("The link was strong. In math, intelligence explained more than half of the differences between students. In English, almost half. In art and design, less than a fifth.", "deary_bars", {}),
 ("That doesn't mean grades are destiny. Effort, sleep, and good teachers matter too. But on paper, IQ hits hard.", "grade_factors", {}),
 ("You'll know this round if you had a classmate who barely studied, and still aced every test.", "big_text", {"lines": ["BARELY STUDIED.", "STILL ACED IT."], "hl": 1, "top": "YOU'LL KNOW THIS ROUND IF..."}),
 ("Round two goes to IQ. If school is a race, IQ gives you a serious head start.", "round_win", {"winner": "IQ", "score": [1, 0]}),

 # R3 PRESSURE
 ("Round three. The pressure.", "round_card", {"n": 3, "title": "THE PRESSURE"}),
 ("Now picture the night before the exam. Same student. Same brain. But this time, panic.", "exam_panic", {}),
 ("A huge review looked at more than one hundred and sixty studies, covering over forty two thousand students in twenty seven countries.", "maccann_globe", {}),
 ("Students with higher emotional intelligence tended to get better grades. And that held even after accounting for intelligence and personality.", "maccann_result", {}),
 ("The lead researcher's explanation? These students may be better at handling anxiety, boredom, and disappointment.", "emotion_meters", {}),
 ("And the researchers warned against testing kids just to label the low scorers. They suggested teaching these skills to whole schools instead.", "no_label", {}),
 ("Think about it. A great brain doesn't help much if fear locks it up the moment you sit down.", "frozen_brain", {}),
 ("You'll know you need this round if you know every answer at home, and forget half of them in the exam room.", "big_text", {"lines": ["KNOW IT AT HOME.", "FORGET IT IN THE ROOM."], "hl": 1, "top": "YOU'LL KNOW YOU NEED THIS IF..."}),
 ("Round three goes to EQ.", "round_win", {"winner": "EQ", "score": [1, 1]}),

 # R4 OFFICE
 ("Round four. The office.", "round_card", {"n": 4, "title": "THE OFFICE"}),
 ("A big 2010 review asked a simple question. Does emotional intelligence actually predict how well you do your job?", "jn_review", {}),
 ("The answer depended on the job. In jobs with lots of emotional labor, where you manage feelings all day, like nursing, sales, or customer service, higher EQ went with better performance.", "labor_jobs", {"mode": "high"}),
 ("But in jobs with little emotional labor, the link actually flipped. It turned negative.", "labor_jobs", {"mode": "low"}),
 ("So EQ isn't magic everywhere. It's a tool. Perfect for some jobs, and not the main tool for others.", "toolbox", {}),
 ("Round four is a split decision. One point each.", "round_win", {"winner": "SPLIT", "score": [2, 2]}),
 ("Most people stop thinking here. Scoreboard tied. But the next four rounds are where it gets personal.", "rounds_board", {"mode": "highlight", "at": 4}),

 # R5 ARGUMENT
 ("Round five. The argument.", "round_card", {"n": 5, "title": "THE ARGUMENT"}),
 ("You're fighting with someone you love. IQ builds the perfect case. Facts, logic, three clear points, and a conclusion.", "logic_case", {}),
 ("And you win. But they go quiet. And the whole room gets cold.", "cold_room", {}),
 ("EQ notices what IQ missed. The fight was never about the dishes. It was about feeling ignored.", "dishes_ignored", {}),
 ("Being right and being understood are two different wins. IQ chases the first. EQ goes after the second.", "big_text", {"lines": ["BEING RIGHT.", "BEING UNDERSTOOD."], "hl": 1}),
 ("You'll know you fight with IQ if you've ever said, I'm just stating facts, and made everything worse.", "just_facts", {}),
 ("Round five goes to EQ.", "round_win", {"winner": "EQ", "score": [2, 3]}),

 # R6 MIRROR
 ("Round six. The mirror.", "round_card", {"n": 6, "title": "THE MIRROR"}),
 ("Anyone, no matter how smart, can be bad at reading themselves. You snap at a friend, and only later realize you weren't angry at him. You were hungry, tired, and stressed about something else.", "snap_friend", {}),
 ("That's the very first skill on Salovey and Mayer's list. Noticing emotions, including your own.", "mirror_feelings", {}),
 ("IQ can tell you what's wrong with the plan. That kind of noticing tells you what's wrong with your day.", "plan_vs_day", {}),
 ("Here's a small habit. When you feel off, stop and ask one question. What am I actually feeling right now? Putting a name on it is where the other three skills begin.", "name_it", {}),
 ("You'll know you need this round if you often feel bad, and can't say why.", "big_text", {"lines": ["YOU FEEL BAD.", "YOU CAN'T SAY WHY."], "hl": 1, "top": "YOU'LL KNOW YOU NEED THIS IF..."}),
 ("Round six goes to EQ.", "round_win", {"winner": "EQ", "score": [2, 4]}),

 # R7 THE TEST
 ("Round seven. The test.", "round_card", {"n": 7, "title": "THE TEST"}),
 ("Most EQ quizzes online just ask you to rate yourself. Are you a good listener? Of course you are. Everybody thinks so.", "self_rate", {}),
 ("Better tests make you prove it. One well known test, called the MSCEIT, asks you to read the emotions in real faces, and solve problems about feelings.", "face_test", {}),
 ("And even then, researchers still debate how much of EQ is truly new, and how much overlaps with personality and plain intelligence.", "overlap", {}),
 ("IQ has more than a century of testing behind it. EQ is a younger science, still settling its rules.", "century_vs_young", {}),
 ("Round seven goes to IQ. Not because feelings don't matter, but because IQ is easier to measure.", "round_win", {"winner": "IQ", "score": [3, 4]}),

 # R8 REAL WINNER
 ("Round eight. Who actually wins?", "round_card", {"n": 8, "title": "WHO ACTUALLY WINS?"}),
 ("So EQ wins four to three. Case closed? Not quite. Because the posters that say EQ matters more than IQ miss something big.", "poster_myth", {}),
 ("Remember that 2010 review? It described emotional intelligence as a chain. First you notice the feeling. Then you understand it. Then you manage it. And then your performance changes.", "cascade", {}),
 ("And here's the twist. The understanding part seemed to lean on cognitive ability. Your IQ helps you make sense of emotions.", "cascade_twist", {}),
 ("So they're not really rivals. They're teammates. IQ helps you solve the problem. EQ helps you solve it with people.", "teammates", {}),
 ("The smartest kid in that classroom wins most when he learns to read the room too.", "big_text", {"lines": ["NOT IQ OR EQ.", "IQ AND EQ."], "hl": 1}),

 # QUIZ
 ("Quick test. Your boss criticizes your work in front of the whole team. A, you prove every point was actually correct, right there. B, you stay calm, ask what they'd change, and fix it later. C, you say nothing, and stew about it all week.", "quiz", {"lines": ["A · Prove you were right", "B · Stay calm, ask, fix it", "C · Say nothing, stew"]}),
 ("A is IQ without EQ. C is neither. B is both working together. Be honest. Which one did you pick?", "quiz_answer", {}),

 # OUTRO
 ("Here's the good news. You don't have to pick a side. You can keep your brain sharp, and still practice noticing, naming, and calming your feelings, one conversation at a time.", "teammates", {"final": True}),
 ("So, which one are you? Team IQ, or team EQ? Comment below. And subscribe, because every day, we decode a new part of the human mind.", "subscribe", {"msg": "I'm team ___"}),
]
