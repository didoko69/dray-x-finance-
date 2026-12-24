TITLE = "Every Brain Glitch That Fools You (Your Brain Is Lying)"
# (spoken text, scene, args)
BEATS = [
 # HOOK
 ("It's 2 AM. You should be asleep. Instead, you're replaying one awkward thing you said three years ago.", "awkward_replay", {}),
 ("And you're sure everyone remembers it. The truth? Most likely, almost nobody does. Your brain just told you they do.", "nobody_remembers", {}),
 ("Here's the thing nobody tells you. You're not crazy. You're not broken. You're running on a brain with glitches.", "big_text", {"lines": ["YOU'RE NOT BROKEN.", "YOUR BRAIN GLITCHES."], "hl": 1}),
 ("Your brain takes in more than it can handle, so it takes shortcuts. Usually they save you. Sometimes, they quietly lie to you.", "brain_shortcuts", {}),
 ("Today we go through ten of those glitches, from the harmless ones, to the ones that can change what you remember.", "glitch_ladder", {"mode": "reveal"}),
 ("Most people never notice anything past level three. And level ten is the one that's fooling you right now.", "glitch_ladder", {"mode": "question"}),

 # L1 FREQUENCY ILLUSION
 ("Level one. Everywhere.", "level_card", {"n": 1, "name": "EVERYWHERE"}),
 ("You buy a new red car. And suddenly, red cars are everywhere. On the highway. Outside your house.", "red_cars", {}),
 ("There aren't more red cars. Your brain just started counting them. Psychologists call this the frequency illusion.", "frequency_counter", {}),
 ("You'll know this one if you've ever learned a new word, and then heard it three times in the same week.", "new_word", {}),

 # L2 SPOTLIGHT
 ("Level two. The spotlight.", "level_card", {"n": 2, "name": "THE SPOTLIGHT"}),
 ("You spill coffee on your shirt before work. All day, you're sure everyone is staring at the stain.", "coffee_stain", {}),
 ("In a famous study, college students had to walk into a room wearing an embarrassing t-shirt with a singer's face on it.", "tshirt_room", {"phase": 1}),
 ("Afterwards, they guessed how many people noticed the shirt. They guessed far too high. Most people in the room were busy thinking about themselves.", "tshirt_room", {"phase": 2}),
 ("That's the spotlight effect. You feel like you're on stage. But everyone else is standing in their own spotlight.", "many_spotlights", {}),
 ("You'll know this one if you've ever skipped the gym, because you thought people would watch you.", "big_text", {"lines": ["NOBODY IS WATCHING", "AS CLOSELY AS YOU THINK."], "hl": 1, "top": "YOU'LL KNOW THIS ONE IF..."}),

 # L3 NEGATIVITY BIAS
 ("Level three. The bad echo.", "level_card", {"n": 3, "name": "THE BAD ECHO"}),
 ("Ten people compliment your outfit. One person makes a joke about it. Which one do you think about that night?", "compliments_one_joke", {}),
 ("That's negativity bias. Your brain gives bad things more weight than good things.", "scale_bad", {}),
 ("For our ancestors, missing a berry was a small loss. Missing a snake could be the end. So a brain that paid extra attention to danger was a brain that survived.", "berry_snake", {}),
 ("The psychologist Roy Baumeister, who has reviewed a lot of research on this, says bad things often hit about two to four times harder than good ones. It's a rough estimate, but the pattern keeps showing up.", "impact_bars", {}),
 ("You'll know this one if one bad review ruins a day that was ninety percent good.", "day_pie", {}),
 ("Most people stop noticing their glitches here. But the next levels don't just change how you feel. They change what you decide.", "glitch_ladder", {"mode": "highlight", "at": 3}),

 # L4 ANCHORING
 ("Level four. The anchor.", "level_card", {"n": 4, "name": "THE ANCHOR"}),
 ("A jacket was two hundred dollars. Now it's eighty. What a deal, right? But would you pay eighty if you'd never seen the two hundred?", "price_tag", {}),
 ("The first number you see becomes an anchor. And everything after it gets measured against it.", "anchor_drop", {}),
 ("In a classic experiment from 1974, Amos Tversky and Daniel Kahneman spun a wheel of fortune in front of people. It was rigged to stop on ten, or on sixty five.", "wheel", {"phase": 1}),
 ("Then they asked, what percent of the countries in the United Nations are African? People who saw ten guessed around twenty five percent. People who saw sixty five guessed around forty five.", "wheel", {"phase": 2}),
 ("A random number from a wheel, pulling their answer. That's how strong an anchor is.", "big_text", {"lines": ["A RANDOM NUMBER", "MOVED THEIR ANSWER."], "hl": 1}),
 ("You'll know this one if you've ever asked for a salary, and the first number on the table decided the rest of the conversation.", "salary_table", {}),

 # L5 CONFIRMATION BIAS
 ("Level five. The yes man.", "level_card", {"n": 5, "name": "THE YES MAN"}),
 ("You already believe something. So you search for it. And somehow, everything you find agrees with you.", "search_bar", {}),
 ("That's confirmation bias. Your brain looks for proof that you're right, and quietly skips the proof that you're wrong.", "filter_funnel", {}),
 ("It's why two people can watch the exact same video, and both walk away more sure they were right.", "two_viewers", {}),
 ("You'll know this one if you've ever decided someone was rude, and then noticed every rude thing they did after that.", "rude_notes", {}),

 # L6 HINDSIGHT
 ("Level six. I knew it.", "level_card", {"n": 6, "name": "I KNEW IT"}),
 ("The game ends. Your team loses. And you say, I knew it. I said that coach was a mistake.", "i_knew_it", {}),
 ("But before the game, you weren't sure at all. Once you know how a story ends, your brain rewrites how sure you were at the start.", "rewrite_past", {}),
 ("That's hindsight bias. The past always looks obvious, because you're looking at it from the end.", "maze_end", {}),
 ("You'll know this one if you've ever said, I had a feeling, after the thing already happened.", "big_text", {"lines": ["\"I HAD A FEELING...\"", "AFTER IT HAPPENED."], "hl": 1, "top": "YOU'LL KNOW THIS ONE IF..."}),

 # L7 INATTENTIONAL BLINDNESS
 ("Level seven. The invisible gorilla. And this is where it gets strange.", "level_card", {"n": 7, "name": "THE INVISIBLE GORILLA"}),
 ("In a famous study by Daniel Simons and Christopher Chabris, people watched a short video and counted how many times a team passed a basketball.", "gorilla", {"phase": 1}),
 ("Partway through, a woman in a gorilla suit walks into the middle of the game, faces the camera, thumps her chest, and walks away.", "gorilla", {"phase": 2}),
 ("About half of the people who watched never saw her.", "gorilla", {"phase": 3}),
 ("When you focus hard on one thing, your brain can delete what you're not looking for. Even something right in front of you.", "focus_beam", {}),
 ("You'll know this one if you've ever searched the whole kitchen for your keys, and they were sitting on the counter the entire time.", "keys_counter", {}),

 # L8 FALSE MEMORY
 ("Level eight. The rewrite.", "level_card", {"n": 8, "name": "THE REWRITE"}),
 ("You think your memory works like a video camera. It doesn't. Every time you remember something, your brain rebuilds it.", "camera_vs_puzzle", {}),
 ("In 1974, Elizabeth Loftus and John Palmer showed students films of car crashes. Then they asked one question, with one word changed.", "crash_question", {"phase": 1}),
 ("How fast were the cars going when they contacted each other? The average guess was about thirty two miles per hour. When they smashed into each other? About forty one.", "crash_question", {"phase": 2}),
 ("A week later, they asked about broken glass. There was none in the film. But about one in three people from the smashed group said they saw it, compared with about one in seven from the hit group.", "broken_glass", {}),
 ("One word planted a memory of something that never happened. And the people remembering it felt sure.", "big_text", {"lines": ["ONE WORD", "PLANTED A MEMORY."], "hl": 1}),
 ("You'll know this one if you and a friend remember the same night completely differently, and you're both certain.", "two_memories", {}),

 # L9 CHOICE BLINDNESS
 ("Level nine. The fake reason.", "level_card", {"n": 9, "name": "THE FAKE REASON"}),
 ("Researchers in Sweden showed people two photos of faces, and asked which one they found more attractive.", "face_cards", {"phase": 1}),
 ("Then, with a magician's trick, they secretly handed over the face the person did not pick, and asked, why did you choose this one?", "face_cards", {"phase": 2}),
 ("Most people didn't notice the swap. And many of them happily explained their choice. One said they liked her earrings. The face they had actually picked had no earrings at all.", "earrings", {}),
 ("The same team tried it with jam and tea in a supermarket. Shoppers tasted two, picked one, then tasted the other. Most of the time, they didn't catch the switch.", "jam_switch", {}),
 ("This is the scary part. Your brain doesn't always know why you do things. Sometimes it decides first, and writes the reason later.", "big_text", {"lines": ["DECIDE FIRST.", "EXPLAIN LATER."], "hl": 1}),

 # L10 BLIND SPOT
 ("Level ten. The blind spot.", "level_card", {"n": 10, "name": "THE BLIND SPOT"}),
 ("And here's the twist. While you watched this, you probably thought of someone. The friend who always says I knew it. The uncle who only reads one side.", "thinking_of_others", {}),
 ("That's the last glitch. Psychologists call it the bias blind spot. We see these glitches clearly in other people, and much less in ourselves.", "blind_spot_mirror", {}),
 ("Because from the inside, your glitches don't feel like glitches. They feel like the truth.", "big_text", {"lines": ["GLITCHES DON'T FEEL", "LIKE GLITCHES."], "hl": 1}),
 ("So you can't delete them. Nobody can. But you can catch them. Wait before you trust the first number. Search for the other side. Ask yourself, am I sure, or does it just feel sure?", "catch_list", {}),

 # QUIZ
 ("Quick test. A phone is marked down from twelve hundred to nine hundred, and you feel like you just saved three hundred dollars. Which glitch is that?", "quiz", {"lines": ["Was $1,200, now $900", "Feels like you saved $300", "Which glitch?"]}),
 ("The anchor. The twelve hundred was the anchor, and nine hundred only looks cheap next to it.", "quiz_answer", {"ans": "THE ANCHOR", "why": "THE FIRST NUMBER SETS THE SCALE"}),
 ("One more. After a breakup, you tell your friends, honestly, I saw it coming from the start. Which glitch?", "quiz", {"lines": ["After a breakup", "\"I saw it coming\"", "Which glitch?"]}),
 ("I knew it. Hindsight bias. The ending makes the beginning look obvious.", "quiz_answer", {"ans": "HINDSIGHT BIAS", "why": "THE ENDING REWRITES THE START"}),

 # OUTRO
 ("So, which glitch fools you the most? The spotlight, making you feel watched? The bad echo, replaying one insult? Or the rewrite, changing what you remember?", "glitch_ladder", {"mode": "outro"}),
 ("Whichever one it is, it doesn't make you stupid. It makes you human. The difference is whether you know the glitch is there.", "big_text", {"lines": ["NOT STUPID.", "HUMAN."], "hl": 1}),
 ("Comment the glitch that fools you most. And subscribe, because every day, we decode a new part of the human mind.", "subscribe", {"msg": "My glitch is ___"}),
]
