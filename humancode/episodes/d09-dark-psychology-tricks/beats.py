TITLE = "Dark Psychology Tricks Used on You Every Day"
# (spoken text, scene, args)
BEATS = [
 # HOOK
 ("It's midnight. You open an app to check one thing.", "midnight_app", {"phase": 1}),
 ("Forty minutes later, you close it. You've got a new subscription, a full cart, and no idea how it happened.", "midnight_app", {"phase": 2}),
 ("You think you just got weak for a second. But every step of that night was designed. Tested. Measured. On millions of people before you.", "ab_test", {}),
 ("So here's the truth. You're not gullible. You're a target. And the tricks are hiding in places you look at every single day.", "big_text", {"lines": ["YOU'RE NOT GULLIBLE.", "YOU'RE A TARGET."], "hl": 1}),
 ("Today we go through ten of them. From a price tag in a store, all the way to a trick that lives inside your own head.", "trick_ladder", {"mode": "reveal"}),
 ("Most people only ever notice the first three. And level ten is the one nobody else even has to play on you.", "trick_ladder", {"mode": "question"}),

 # L1 THE .99
 ("Level one. The point ninety nine.", "level_card", {"n": 1, "name": "THE .99"}),
 ("Nine ninety nine. Your brain reads the first digit, sees a nine, and files it as nine dollars. Not ten.", "left_digit", {}),
 ("Researchers at MIT and the University of Chicago tested this in a real clothing catalog. They printed the same clothes at three different prices. Forty four, forty nine, and fifty four dollars.", "catalog_three", {"phase": 1}),
 ("Forty four and fifty four sold almost the same. But the forty nine dollar version sold noticeably more. The higher price, ending in nine, beat the cheaper one.", "catalog_three", {"phase": 2}),
 ("You'll know this one if you've ever felt a price was cheap, just because it didn't start with the next number.", "big_text", {"lines": ["IT FELT CHEAP.", "IT ENDED IN NINE."], "hl": 1, "top": "YOU'LL KNOW THIS ONE IF..."}),

 # L2 DECOY
 ("Level two. The decoy.", "level_card", {"n": 2, "name": "THE DECOY"}),
 ("The cinema sells a small popcorn, and a large. Then they add a medium, priced just under the large.", "popcorn", {"phase": 1}),
 ("Nobody really wants the medium. Its only job is to make the large look like a deal. So you buy the large.", "popcorn", {"phase": 2}),
 ("Researchers call this the decoy effect. An option you'll never choose quietly changes which one you do choose.", "decoy_scale", {}),
 ("You'll know this one if there's always one option on the menu that seems to exist for no reason.", "menu_board", {}),

 # L3 FRAME
 ("Level three. The frame.", "level_card", {"n": 3, "name": "THE FRAME"}),
 ("Seventy five percent lean, or twenty five percent fat. It's the same meat. The same number. Just turned around.", "beef_labels", {}),
 ("In a 1988 study, people rated beef labeled seventy five percent lean as better than beef labeled twenty five percent fat. Even after they tasted it, the label still pulled their opinion, just a little less.", "taste_test", {}),
 ("Ninety percent survival sounds safe. Ten percent death sounds terrifying. Your brain reacts to the frame before it ever checks the math.", "frame_flip", {}),
 ("You'll know this one if a deal felt good, and you can't remember a single real number from it.", "big_text", {"lines": ["IT FELT GOOD.", "YOU NEVER CHECKED THE MATH."], "hl": 1, "top": "YOU'LL KNOW THIS ONE IF..."}),

 # L4 CROWD
 ("Level four. The crowd.", "level_card", {"n": 4, "name": "THE CROWD"}),
 ("Bestseller. Most popular. Ten thousand people bought this today.", "crowd_badges", {}),
 ("In one hotel study, a card asked guests to reuse their towels to help the environment. About thirty five percent did.", "towel_card", {"phase": 1}),
 ("Then the card changed. It said most guests at this hotel reuse their towels. Reuse jumped to about forty four percent. Same towel. Same guest. One sentence about other people.", "towel_card", {"phase": 2}),
 ("Psychologists call it social proof. When you're unsure, you copy the crowd. And a crowd is very easy to fake.", "fake_crowd", {}),
 ("You'll know this one if you've ever picked a restaurant only because it had a line outside.", "restaurant_line", {}),

 # L5 DEFAULT
 ("Level five. The default.", "level_card", {"n": 5, "name": "THE DEFAULT"}),
 ("The box is already ticked. Subscribe to our newsletter. Share my data with partners. Auto renew, on.", "ticked_boxes", {}),
 ("In one online experiment, people were asked to decide about becoming organ donors. When donating was the default, eighty two percent stayed donors. When not donating was the default, only forty two percent chose to donate.", "donor_bars", {}),
 ("Same people. Same decision. The only thing that changed was which box came already ticked.", "big_text", {"lines": ["SAME DECISION.", "DIFFERENT TICKED BOX."], "hl": 1}),
 ("Because doing nothing feels like no choice at all. But somebody chose it for you.", "nothing_choice", {}),
 ("Most people only catch the first five. They live in stores and menus. But the next five live in your phone, your relationships, and finally, your own head.", "trick_ladder", {"mode": "highlight", "at": 5}),

 # L6 FREE TRIAL
 ("Level six. The free trial.", "level_card", {"n": 6, "name": "THE FREE TRIAL"}),
 ("Try it free for thirty days. No risk. Cancel anytime.", "free_trial", {"phase": 1}),
 ("But after thirty days, it doesn't feel like a trial anymore. It feels like yours. And losing something that's yours hurts more than never having it.", "free_trial", {"phase": 2}),
 ("In a famous experiment, some students were given a coffee mug, and others were not. The mug owners wanted about seven dollars to sell it. The others would only pay about three. The same mug, worth more than twice as much, just because it was theirs.", "mug_prices", {}),
 ("You'll know this one if you're still paying for something you stopped using months ago.", "still_paying", {}),

 # L7 GUILT BUTTON
 ("Level seven. The guilt button.", "level_card", {"n": 7, "name": "THE GUILT BUTTON"}),
 ("A pop up offers you a discount. The yes button is big and bright. The no button says, no thanks, I don't like saving money.", "guilt_popup", {}),
 ("Designers call this confirmshaming. They can't force you to say yes. So they make saying no feel embarrassing.", "shame_no", {}),
 ("And it's part of a bigger family. Cancel buttons hidden five menus deep. Extra items sneaking into your cart. In 2022, the US Federal Trade Commission warned about these tricks, which it calls dark patterns.", "dark_patterns", {}),
 ("You'll know this one if you've ever clicked yes, just so a website would stop making you feel bad.", "big_text", {"lines": ["YOU CLICKED YES", "TO STOP FEELING BAD."], "hl": 1, "top": "YOU'LL KNOW THIS ONE IF..."}),

 # L8 SLOT MACHINE
 ("Level eight. The slot machine. And this one is in your pocket right now.", "level_card", {"n": 8, "name": "THE SLOT MACHINE"}),
 ("In the twentieth century, the psychologist B F Skinner found something strange. Pigeons pressed a lever more often when food came at random, than when it came every time.", "pigeon_lever", {}),
 ("Now look at your phone. You pull down to refresh. Sometimes there's something new. Usually there isn't. You never know which, so you pull again.", "pull_refresh", {}),
 ("The engineer who created pull to refresh later said, pull to refresh is addictive. These are not good things.", "quote_card", {"q": ["\"PULL-TO-REFRESH IS ADDICTIVE...", "THESE ARE NOT GOOD THINGS.\""], "who": "LOREN BRICHTER, ITS CREATOR"}),
 ("You'll know this one if you've ever checked your phone, found nothing, and checked it again a minute later.", "check_again", {}),

 # L9 MIRROR
 ("Level nine. The mirror.", "level_card", {"n": 9, "name": "THE MIRROR"}),
 ("This one doesn't come from a screen. It comes from a person.", "mirror_two", {"phase": 1}),
 ("In a study in the Netherlands, a waitress repeated half her customers' orders back to them, word for word. With the other half, she just said something friendly, like, coming right up.", "waitress_order", {}),
 ("The customers she copied left bigger tips. One report said the average tip almost doubled.", "tip_jar", {}),
 ("When someone mirrors your words, your posture, your energy, you feel understood. And when you feel understood, your guard drops.", "mirror_two", {"phase": 2}),
 ("It's mostly harmless. Good friends do it naturally. But a salesperson, a scammer, or a smooth talker can do it on purpose.", "mirror_roles", {}),

 # L10 YOURSELF
 ("Level ten. The one you play on yourself.", "level_card", {"n": 10, "name": "YOURSELF"}),
 ("Here's the twist. After all these tricks, the last one doesn't need anyone else. You already paid, so you keep going.", "big_text", {"lines": ["YOU ALREADY PAID.", "SO YOU KEEP GOING."], "hl": 1}),
 ("In a 1985 study, people imagined buying two ski trips for the same weekend. A one hundred dollar trip, and a fifty dollar trip they'd enjoy more. They could only use one. More than half picked the hundred dollar trip, the one they'd enjoy less.", "ski_trips", {}),
 ("In the same research, people who paid full price for a theater season went to more shows early in the season, than people who got a discount.", "theater_seats", {}),
 ("Psychologists call this the sunk cost effect. The movie is terrible, but you paid, so you stay. The relationship is over, but you've given it years, so you stay.", "sunk_boat", {}),
 ("The money, the time, the years are already gone. And the only question that matters is, from here, is this still worth it?", "big_text", {"lines": ["THE PAST IS SPENT.", "IS IT STILL WORTH IT?"], "hl": 1}),

 # QUIZ
 ("Quick test. An app shows three plans. Basic for five dollars. Pro for twelve. And Pro Plus for thirteen. Which trick is that?", "quiz", {"lines": ["Basic · $5", "Pro · $12", "Pro Plus · $13"]}),
 ("The decoy. The Pro plan is there to make Pro Plus look like a steal.", "quiz_answer", {"ans": "THE DECOY", "why": "ONE OPTION EXISTS TO SELL ANOTHER"}),
 ("One more. You finish a terrible book only because you're already halfway through. Which trick?", "quiz", {"lines": ["A terrible book", "Already halfway through", "You keep reading anyway"]}),
 ("The one you play on yourself. Sunk cost. The pages you read are gone either way.", "quiz_answer", {"ans": "SUNK COST", "why": "THE PAST IS SPENT EITHER WAY"}),

 # OUTRO
 ("So, which trick gets you the most? The point ninety nine? The free trial? Or the slot machine in your pocket?", "trick_ladder", {"mode": "outro"}),
 ("Knowing these won't make you immune. Nobody is. But every time you notice one, you get a second to think. And that second is where your choice comes back.", "big_text", {"lines": ["NOTICE THE TRICK.", "TAKE BACK THE CHOICE."], "hl": 1}),
 ("Comment the trick that gets you every time. And subscribe, because every day, we decode a new part of the human mind.", "subscribe", {"msg": "The trick that gets me: ___"}),
]
