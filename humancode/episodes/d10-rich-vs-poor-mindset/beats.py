TITLE = "Rich Mindset vs Poor Mindset: It's in Your Head"
# (spoken text, scene, args)
BEATS = [
 # HOOK
 ("It's the twenty eighth of the month. Payday is four days away, and your banking app says eleven dollars.", "bank_app", {}),
 ("You open the fridge, and you're already doing math. Bus fare. Phone data. One more meal. What can wait, and what can't.", "fridge_math", {}),
 ("Then someone asks about your five year plan. And your brain just goes blank.", "blank_plan", {}),
 ("Here's what nobody tells you. You're not bad with money. Your brain is out of space.", "big_text", {"lines": ["YOU'RE NOT BAD WITH MONEY.", "YOUR BRAIN IS OUT OF SPACE."], "hl": 1}),
 ("Today, the rich mindset and the poor mindset go head to head. Eight rounds, and every one of them is backed by real research.", "rounds_board", {"mode": "reveal"}),
 ("And the last round has nothing to do with how much money you have.", "rounds_board", {"mode": "question"}),

 # R1 TUNNEL
 ("Round one. The tunnel.", "round_card", {"n": 1, "title": "THE TUNNEL"}),
 ("When money is tight, your attention narrows. Rent. Fees. Tonight's dinner. Everything else fades to black.", "tunnel", {}),
 ("Researchers from Chicago, Harvard, and Princeton tested this with a game a lot like Angry Birds. Some players got fifteen shots per round. Others got only three.", "shots_game", {"phase": 1}),
 ("The players with three shots aimed longer, and focused harder on every single one. Scarcity made them sharper.", "shots_game", {"phase": 2}),
 ("But in a trivia version of the game, the players with less time paid for it later. They scored lower on tests of alertness.", "alert_drop", {}),
 ("The poor mindset asks, how do I survive today? The rich mindset has the space to ask, what about next year?", "compare", {"poor": "SURVIVE TODAY", "rich": "PLAN NEXT YEAR"}),
 ("You'll know you're in the tunnel if you handle every emergency perfectly, but you haven't thought about next month in weeks.", "big_text", {"lines": ["GREAT AT EMERGENCIES.", "NO IDEA ABOUT NEXT MONTH."], "hl": 1, "top": "YOU'LL KNOW YOU'RE HERE IF..."}),

 # R2 BANDWIDTH
 ("Round two. The bandwidth tax.", "round_card", {"n": 2, "title": "THE BANDWIDTH TAX"}),
 ("At a mall in New Jersey, researchers stopped about four hundred shoppers, and asked them to think about a car repair.", "mall_survey", {}),
 ("For some, an easy one. One hundred and fifty dollars. For others, a hard one. Fifteen hundred.", "repair_bills", {}),
 ("Then everyone took the same thinking tests. With the easy bill, rich and poor did equally well. With the hard bill, lower income people did much worse. The richer people barely noticed.", "test_bars", {}),
 ("The researchers said the drop was similar to losing thirteen IQ points, or an entire night's sleep. Just from thinking about a bill.", "iq_sleep", {}),
 ("Then they tested four hundred and sixty four sugarcane farmers in India, before and after the harvest. Same farmers. Same tests. After the harvest money came in, they did better.", "farmers", {}),
 ("As one of the researchers put it, it's not about being a poor person. It's about living in poverty.", "quote_card", {"q": ["\"IT'S NOT ABOUT BEING A POOR PERSON.", "IT'S ABOUT LIVING IN POVERTY.\""], "who": "ELDAR SHAFIR, PRINCETON"}),
 ("You'll know this one if a money worry follows you into everything else you try to do.", "worry_follow", {}),

 # R3 BORROW
 ("Round three. The borrow.", "round_card", {"n": 3, "title": "THE BORROW"}),
 ("Back to the games. In one version, players could borrow from their future. One extra shot now, in exchange for two fewer later.", "borrow_trade", {}),
 ("The players with plenty were barely hurt by borrowing. But the players with little borrowed a bigger share of what they had, and their scores dropped, especially when they had to pay back double.", "borrow_scores", {}),
 ("Sound familiar? The quick loan. Buy now, pay later. Borrowing from next month, just to survive this one.", "pay_later", {}),
 ("To be fair, some researchers called this study contested. A lab game is not real poverty. But the pattern is hard to ignore.", "contested", {}),
 ("The poor mindset borrows from tomorrow to fix today. The rich mindset protects tomorrow, even when today is hard.", "compare", {"poor": "BORROW FROM TOMORROW", "rich": "PROTECT TOMORROW"}),
 ("You'll know you're here if next month's money is already spent, before it even arrives.", "big_text", {"lines": ["NEXT MONTH'S MONEY.", "ALREADY SPENT."], "hl": 1, "top": "YOU'LL KNOW YOU'RE HERE IF..."}),
 ("Most people think that's the whole story. Rich people are just smarter with money. But the next rounds get a lot stranger.", "rounds_board", {"mode": "highlight"}),

 # R4 WAIT
 ("Round four. The wait.", "round_card", {"n": 4, "title": "THE WAIT"}),
 ("You've heard of the marshmallow test. Kids who could wait for a second treat supposedly grew up to be more successful.", "marsh_plate", {}),
 ("In 2018, researchers tested that idea again, with more than nine hundred children.", "kids_grid", {}),
 ("Waiting longer was linked to slightly better school skills as teenagers. But once they accounted for the child's family background and early home life, that link disappeared.", "link_vanish", {}),
 ("So waiting wasn't a magic personality trait. A lot of it came from the life around the child.", "child_home", {}),
 ("You'll know this one if you've ever been called impatient, by someone who always knew there would be more.", "big_text", {"lines": ["CALLED IMPATIENT", "BY SOMEONE WHO ALWAYS HAD MORE."], "hl": 1, "top": "YOU'LL KNOW THIS ONE IF..."}),

 # R5 BELIEF
 ("Round five. The belief.", "round_card", {"n": 5, "title": "THE BELIEF"}),
 ("In Chile, researchers studied more than one hundred and sixty eight thousand tenth graders. Almost every public school in the country.", "chile_students", {}),
 ("The lowest income students were twice as likely to believe that intelligence is fixed. That you're either born smart, or you're not.", "fixed_twice", {}),
 ("But the poorest students who believed they could grow, scored as well as fixed mindset students whose families earned about thirteen times more.", "growth_match", {}),
 ("Before you get too excited, other large reviews found that mindset's average effect is small. Researchers still debate how much it really matters.", "debate_scale", {}),
 ("Still, the poor mindset says, I'm just not a money person. The rich mindset says, I can learn this.", "compare", {"poor": "NOT A MONEY PERSON", "rich": "I CAN LEARN THIS"}),

 # R6 FINISH LINE
 ("Round six. The finish line.", "round_card", {"n": 6, "title": "THE FINISH LINE"}),
 ("How much money would make you happy? Most people name a number, and picture a finish line.", "finish_line", {}),
 ("In 2010, a famous study said everyday happiness rose with income, but leveled off around seventy five thousand dollars a year.", "income_chart", {"phase": 1}),
 ("Then in 2021, another researcher found happiness kept climbing, well past that number.", "income_chart", {"phase": 2}),
 ("So the two sides teamed up. In 2023, they found that for most people, more money does come with more happiness. But for the unhappiest group, it rises until about a hundred thousand, and then it flattens.", "income_chart", {"phase": 3}),
 ("Money can fix money problems. It can't fix every problem.", "big_text", {"lines": ["MONEY FIXES MONEY PROBLEMS.", "NOT EVERY PROBLEM."], "hl": 1}),
 ("You'll know you're here if your finish line moves every time you get close to it.", "moving_line", {}),

 # R7 JACKPOT
 ("Round seven. The jackpot.", "round_card", {"n": 7, "title": "THE JACKPOT"}),
 ("You've heard the stories. Lottery winners who end up broke and miserable.", "lottery_myth", {}),
 ("But a big Swedish study of lottery players found something else. Large prize winners were more satisfied with their lives. And it lasted for over a decade.", "sweden_years", {}),
 ("The effect on everyday happiness and mental health was much smaller though. Money changed how they judged their life, more than how each day felt.", "two_meters", {}),
 ("So the rich mindset doesn't pretend money is meaningless. It knows exactly what money can buy, and what it can't.", "big_text", {"lines": ["WHAT MONEY CAN BUY.", "WHAT IT CAN'T."], "hl": 1}),

 # R8 GIVE
 ("Round eight. The give.", "round_card", {"n": 8, "title": "THE GIVE"}),
 ("Researchers handed people five or twenty dollars. Some had to spend it on themselves. Others on someone else. A gift for a friend, or a donation.", "envelopes", {}),
 ("That evening, the people who spent on others reported a bigger boost in happiness. And the amount didn't seem to matter at all.", "give_bars", {}),
 ("Because scarcity whispers, hold on tight, there's never enough. Giving tells your brain, I have enough to share.", "big_text", {"lines": ["THERE'S NEVER ENOUGH.", "I HAVE ENOUGH TO SHARE."], "hl": 1, "strike": 0}),
 ("You'll know you're here if buying a friend lunch makes you feel richer than buying yourself something new.", "friend_lunch", {}),

 # QUIZ
 ("Quick test. Your phone breaks two days before payday. An app offers cash now, but you pay back double next month. Which round is this?", "quiz", {"lines": ["Your phone breaks", "Payday is 2 days away", "Cash now, pay back double"]}),
 ("The borrow. The tunnel only sees today, so tomorrow pays the price.", "quiz_answer", {"ans": "THE BORROW", "why": "TOMORROW PAYS FOR TODAY"}),
 ("One more. You get a raise, and a month later, you want the next number. Which round?", "quiz", {"lines": ["You get a raise", "One month later", "You want the next number"]}),
 ("The finish line. It moved again.", "quiz_answer", {"ans": "THE FINISH LINE", "why": "IT KEEPS MOVING"}),

 # OUTRO
 ("So, which mind is running you right now? The tunnel? The borrow? Or the finish line that keeps moving?", "rounds_board", {"mode": "outro"}),
 ("Here's the real twist. The poor mindset isn't a character flaw. It's what scarcity does to any brain. So protect your bandwidth. Make money decisions when you're calm, not desperate. Build even a tiny buffer. And give, even a little.", "tips", {}),
 ("This isn't financial advice. It's what the research shows about your mind.", "big_text", {"lines": ["NOT FINANCIAL ADVICE.", "JUST YOUR MIND."], "hl": 1}),
 ("Comment the round that hit you the hardest. And subscribe, because every day, we decode a new part of the human mind.", "subscribe", {"msg": "The round that hit me: ___"}),
]
