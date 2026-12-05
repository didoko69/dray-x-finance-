def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
SU = lambda x, y=1000, s=1, p='stand', f=0, e=None, v=0, **k: A('suit', x, y, s, p, f, e, v=v, **k)
WK = lambda x, y=1000, s=1, p='stand', f=0, e=None, v=0, **k: A('worker', x, y, s, p, f, e, v=v, **k)
PX = lambda x, y=1000, s=1, p='stand', f=0, e=None, v=0, **k: A('pax', x, y, s, p, f, e, v=v, **k)
def fc(a, z=2.3, z1=None, shake=0, dx=0):
    return dict(cam=(a['x'] + dx, a['y'] - 210 * a['s'] + 40, z, z1 or z * 1.08, 0, 0, shake), actors=[a])
S = []
def V(text, env, light='day', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), au=None, voice='nar', card=None, gap=.3, fc_=None, cuts=None, **kw):
    if fc_: cam = fc_['cam']; actors = list(fc_['actors']) + list(actors)
    d = dict(text=text, env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card, au=au or {'mystery': .5, 'tension': .3}, gap=gap, voice=voice)
    if cuts: d['cuts'] = cuts
    d.update(kw); S.append(d)
def CUT(env=None, light='day', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), card=None, fc_=None, **kw):
    if fc_: cam = fc_['cam']; actors = list(fc_['actors']) + list(actors)
    d = dict(env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card); d.update(kw); return d
def CARD(c, dur=2.2, au=None, **kw):
    d = dict(text=None, dur=dur, env='card', card=c, cam=[960, 540, 1, 1, 0, 0], actors=[], fx=[], light='', au=au or {'hit': .8, 'drop': 1}, gap=0); d.update(kw); S.append(d)
C = lambda **k: k
CH = lambda n, a: CARD(C(t='chapter', n=n, a=a), 2.4, {'hit': .9, 'drop': 1, 'riser': .5})
MAV = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=3, **k)
CBN = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=4, **k)
SAVER = lambda x, y=1000, s=1, p='stand', f=0, e='soft', **k: PX(x, y, s, p, f, e, v=1, **k)
CROWD = [PX(260 + i * 200, 1000, .8, 'stand', i % 2, 'soft', v=i) for i in range(8)]
SCARED = [PX(260 + i * 200, 1000, .8, 'stand', i % 2, 'fear', v=i) for i in range(8)]
F3 = lambda title, rows: C(t='facts', title=title, rows=rows)

# ================= COLD OPEN =================
V("On December thirteenth, 2016, about three million Nigerians got the same message. Their money was frozen. Twelve days before Christmas.", 'card', card=C(t='bignum', v=3000000, fmt='raw', label='MEMBERS IN NIGERIA · DECEMBER 2016', sub="Founder Sergei Mavrodi's own figure (CNN)"), au={'tension': .8, 'hit': .8}, gap=.1)
V("They had joined a scheme called MMM. It promised thirty percent. Not a year. Every month.", 'card', card=C(t='bignum', v=30, fmt='raw', suf='% A MONTH', label='THE PROMISE', sub='CNN; Nigeria SEC'), au={'tension': .8, 'hit': .6})
V("So what happened to MMM Nigeria? How did millions of people hand their savings to a website?", 'street', 'night', (960, 600, 1.0, 1.25, 0, 0), SCARED[:5], au={'tension': .9, 'mystery': .6})
V("Three questions. How did it work? Who tried to warn them? And where did the money go?", 'card', card=F3('3 QUESTIONS', [['1', 'How did MMM work?'], ['2', 'Who tried to warn people?'], ['3', 'Where did the money go?']]), au={'tension': .7, 'pops': 1})
V("The answers start with one man in Moscow, and a scheme that had already collapsed once before.", 'office', 'dim', fc_=fc(MAV(960, 1000, 1.0, 'stand', 0, 'det'), 2.2, 2.5), au={'mystery': .9, 'tension': .6, 'drop_after': 1}, gap=.6)
CARD(C(t='title', a='MMM NIGERIA'), 2.0, {'hit': 1, 'drop': 1})

# ================= CHAPTER 1 — THE MAN FROM MOSCOW =================
CH(1, 'THE MAN FROM MOSCOW')
V("His name was Sergei Mavrodi. In 1989, in Moscow, he co-founded a company called MMM.", 'office', 'day', fc_=fc(MAV(960, 1000, 1.0, 'stand', 0, 'det'), 2.2), hl='SERGEI MAVRODI · MMM FOUNDER', au={'warm': .4, 'mystery': .5})
V("In February 1994, MMM began selling shares to ordinary Russians. Millions bought in.", 'tvstudio', 'day', (960, 560, 1.0, 1.15, 0, 0), [MAV(960, 1000, 1.0, 'point', 0, 'det')], au={'warm': .6, 'crowdpanic': .1})
V("Here is the strange part. Many investors knew it was a pyramid. They hoped to get out before it fell.", 'street', 'dim', (960, 600, 1.0, 1.15, 0, 0), CROWD[:6], fx=['crowdq'], au={'mystery': .6})
V("But nothing real was behind it. Early buyers were paid with money from newer buyers.", 'card', card=C(t='flow', title='A PONZI SCHEME', nodes=['New people pay in', 'Old people get paid', 'Needs more new people', 'New money stops'], endRed=1, note='How every Ponzi scheme works'), au={'tension': .7, 'pops': 1})
V("In July 1994, it collapsed. Estimates say between five and ten million people lost their savings.", 'card', card=F3('MMM RUSSIA · 1994', [['JULY', 'The scheme collapses'], ['5-10M', 'People who lost savings (estimates)'], ['AUG', 'Mavrodi arrested for tax evasion']]), au={'tension': .9, 'hit': .7})
V("Mavrodi was elected to Russia's parliament that same year. A seat in parliament gave him immunity from prosecution. For a while.", 'court', 'dim', (960, 560, 1.0, 1.15, 0, 0), [MAV(960, 1000, 1.0, 'stand', 0, 'det')], au={'tension': .6})
V("In 1997 he declared MMM bankrupt and disappeared. In 2003, he was arrested again.", 'court', 'dim', fc_=fc(MAV(960, 1000, 1.0, 'stand', 0, 'det'), 2.1, 2.3), au={'mystery': .6})
V("In 2007, a Moscow court convicted him of fraud and sentenced him to four and a half years. He had already served most of it.", 'prison', 'dim', fc_=fc(MAV(960, 1000, 1.0, 'stand', 0, 'sad'), 2.2, 2.4), au={'mystery': .6, 'tension': .5})
V("Most people would stop there. Mavrodi did not. In 2011, he launched MMM again. This time, worldwide.", 'skyline', 'night', (960, 700, 1.0, 1.2, 0, 0), au={'mystery': .8})
V("He called it MMM Global. Same idea. New countries. And now it ran on the internet, with no offices at all.", 'office', 'night', (960, 700, 1.3, 1.45, 0, 0), [MAV(960, 1000, 1.0, 'sit', 0, 'det')], au={'mystery': .7})
V("India. China. South Africa. Zimbabwe. And, in November 2015, Nigeria.", 'card', card=C(t='timeline', title='MMM GOES GLOBAL', items=[['2011', 'MMM Global launched'], ['2011-16', 'India, China, S. Africa, Zimbabwe'], ['NOV 2015', 'MMM Nigeria launches']], hi=2), au={'tension': .6, 'pops': 1})
V("In South Africa, it advertised one percent a day, or thirty percent a month. When it ran into trouble there, MMM blamed persecution by the media.", 'card', card=F3('BEFORE NIGERIA', [['1% A DAY', 'Claimed in South Africa'], ['30%', 'A month'], ['MEDIA', 'Blamed when it failed']]), au={'tension': .6, 'pops': 1})
V("Nigeria would become one of its biggest markets. And the promise there was even simpler.", 'street', 'day', (960, 600, 1.0, 1.15, 0, 0), CROWD[:5], au={'mystery': .8, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 2 — PROVIDE HELP, GET HELP =================
CH(2, 'PROVIDE HELP, GET HELP')
V("MMM Nigeria did not call itself an investment. It called itself a mutual aid community. Ordinary people helping each other.", 'card', card=C(t='quote', q='A mutual aid fund where ordinary people help each other.', who='— How MMM described itself'), au={'warm': .6, 'hit': .4})
V("Here is how it worked. You chose to provide help. MMM matched you with another member.", 'home', 'day', fc_=fc(SAVER(960, 1000, 1.0, 'stand', 0, 'soft'), 2.1, 2.3), au={'warm': .5})
V("You sent your money straight into that stranger's bank account. No company account. No office.", 'card', card=C(t='flow', title='PROVIDE HELP', nodes=['You join', 'MMM names a member', 'You pay their bank account', 'Your balance grows 30%/month'], note='CNN, 2016'), au={'mystery': .6, 'pops': 1})
V("Your balance was counted in points called Mavros. And they grew by thirty percent a month.", 'home', 'day', (960, 760, 1.4, 1.55, 0, 0), [SAVER(960, 1000, 1.0, 'sit', 0, 'soft')], au={'warm': .5})
V("Later, you asked to get help. Then a newer member was told to pay you.", 'card', card=C(t='flow', title='GET HELP', nodes=['You ask to get help', 'MMM names a newer member', 'They pay your account', 'The circle needs new people'], endRed=1, note='CNN, 2016'), au={'mystery': .7, 'pops': 1})
V("Think of a party where every guest's present is paid for by the next guest through the door. It works, as long as the door never closes.", 'street', 'day', (960, 600, 1.0, 1.15, 0, 0), CROWD[2:7], au={'mystery': .6})
V("And for many people, at first, it really did pay. One member told CNN he put in fifty thousand naira, and made sixty thousand profit in two months.", 'card', card=C(t='compare', title='ONE MEMBER, TWO MONTHS (CNN)', a=['PUT IN', 50000], b=['PROFIT', 60000], cur='N', bcol='#2f8f4e', note='Naira; as reported by CNN, Dec 2016'), au={'warm': .7, 'hit': .5})
V("Then he stopped. Not everyone did.", 'home', 'dim', fc_=fc(SAVER(960, 1000, 1.0, 'stand', 0, 'det'), 2.3, 2.5), au={'mystery': .8})
V("Compare thirty percent a month with what a bank paid. One member told CNN banks paid up to about five. MMM paid thirty.", 'card', card=C(t='compare', title='THE PITCH IN 2016', a=['BANK', 5], b=['MMM', 30], fmt='raw', unit='%', bcol='#c8392f', note='Member quoted by CNN'), au={'tension': .6, 'hit': .5})
V("And timing helped MMM. In August 2016, Nigeria officially went into recession, for the first time in more than twenty years. For many families, MMM looked like a way out.", 'home', 'dim', (960, 760, 1.4, 1.55, 0, 0), [SAVER(760, 1000, 1.0, 'sit', 0, 'sad'), PX(1160, 1000, .9, 'stand', 1, 'soft', v=4)], au={'sad': .5})
V("There were bonuses too. Ten percent for bringing in a new member. So every member had a reason to recruit.", 'card', card=F3('THE EXTRAS', [['30%', 'A month on your Mavros'], ['10%', 'For each person you recruit'], ['BONUSES', 'For joining and staying']]), au={'warm': .6, 'pops': 1})
V("Members brought friends, family, even church groups. By late 2016, Mavrodi said three million Nigerians had joined.", 'street', 'day', (960, 600, 1.0, 1.2, 0, 0), CROWD, fx=['crowdq'], au={'warm': .5, 'crowdpanic': .1})
V("But not everyone was cheering. Some very important people were already sounding the alarm.", 'bankext', 'dim', (960, 600, 1.0, 1.2, 0, 0), au={'mystery': .9, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 3 — THE WARNINGS =================
CH(3, 'THE WARNINGS')
V("In August 2016, Nigeria's Securities and Exchange Commission issued a public alert about MMM.", 'card', card=C(t='headline', paper='THE DAILY LEDGER', date='AUGUST 2016', h='REGULATOR WARNS: MMM IS A PONZI SCHEME', sub='Nigeria SEC: not registered, no business model'), au={'tension': .8, 'hit': .7})
V("Its words were blunt.", 'card', card=C(t='quote', q="No tangible business model hence it's a Ponzi Scheme, where returns are paid from other people's invested sum.", who='— Nigeria SEC, 2016 (via Nairametrics)'), au={'tension': .7, 'hit': .5})
V("The Central Bank of Nigeria told citizens not to get involved. Its consumer protection head called MMM a wonder bank.", 'bankext', 'day', fc_=fc(CBN(960, 1000, 1.0, 'stand', 0, 'det'), 2.2), hl="CENTRAL BANK OF NIGERIA", au={'tension': .6})
V("Her message to the public was simple.", 'card', card=C(t='quote', q='Desist from participating, because they are fraudulent.', who='— Central Bank of Nigeria consumer protection head (CNN)'), au={'tension': .7, 'hit': .5})
V("The anti-corruption agency, the EFCC, said it was monitoring the scheme. Lawmakers told security agencies to arrest its promoters.", 'court', 'dim', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .7})
V("Even churches were split. CNN reported some pastors let MMM promoters speak from the pulpit, while others warned their members against it.", 'street', 'day', (960, 600, 1.0, 1.15, 0, 0), CROWD[1:6], au={'mystery': .6})
V("So why did people keep joining? Here is the twist. MMM was honest about being risky.", 'office', 'dim', fc_=fc(MAV(960, 1000, 1.0, 'stand', 0, 'det'), 2.2, 2.4), au={'mystery': 1})
V("Its own message to members said: use your spare money, and spare money only.", 'card', card=C(t='quote', q='Use your #SpareMoney and #SpareMoney only.', who='— MMM Nigeria, December 2016 (Pulse)'), au={'mystery': .8, 'hit': .4})
V("Many members did not see a crime. One told CNN it was like a charity, where you provide help and get help.", 'home', 'day', fc_=fc(SAVER(960, 1000, 1.0, 'stand', 0, 'soft'), 2.1, 2.3), au={'warm': .4})
V("And Mavrodi wrote an open letter to Nigeria's government. In it, he said the quiet part out loud.", 'office', 'night', (960, 700, 1.3, 1.45, 0, 0), [MAV(960, 1000, 1.0, 'sit', 0, 'det')], au={'mystery': .8})
V("MMM produces nothing, he wrote. But nothing gets out of the country either.", 'card', card=C(t='quote', q='MMM produces nothing, but nothing gets out of the country either.', who='— Sergei Mavrodi, open letter, December 2016 (CNN)'), au={'tension': .8, 'hit': .6})
V("He argued the money was simply redistributed among the citizens of Nigeria. He meant it as a defence. It was a description of a Ponzi scheme.", 'office', 'dim', fc_=fc(MAV(960, 1000, 1.0, 'stand', 0, 'det'), 2.2, 2.4), au={'mystery': .8})
V("In other words, no profit was being made anywhere. The money was only moving from one Nigerian to another.", 'card', card=C(t='flow', title='WHERE THE 30% CAME FROM', nodes=['No business', 'No profit', 'Only new members', 'Paying old members'], endRed=1, note='Nigeria SEC; Mavrodi letter (CNN)'), au={'tension': .8, 'pops': 1})
V("In November, MMM even held a humanitarian week and gave relief goods worth five million naira to camps in Abuja.", 'street', 'day', (960, 600, 1.0, 1.15, 0, 0), CROWD[1:6], au={'warm': .5})
V("It looked generous. It looked solid. And one month later, the door closed.", 'street', 'night', (960, 600, 1.0, 1.25, 0, 0), SCARED[1:6], au={'mystery': 1, 'tension': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 4 — THE FREEZE =================
CH(4, 'THE FREEZE')
V("December thirteenth, 2016. Members open the site and find a letter.", 'home', 'night', fc_=fc(SAVER(960, 1000, 1.0, 'sit', 0, 'fear'), 2.2, 2.5), au={'tension': .9, 'tick': .5})
V("As usual in the New Year season, it said, the system is experiencing heavy workload.", 'card', card=C(t='quote', q='As usual in the New Year season, the system is experiencing heavy workload.', who='— MMM letter to members, December 13, 2016 (ICIR)'), au={'tension': .8, 'hit': .5})
V("All confirmed Mavros, it went on, will be frozen for a month.", 'card', card=C(t='headline', paper='MARKET WATCH DAILY', date='DECEMBER 13, 2016', h='MMM NIGERIA FREEZES MEMBERS\' MONEY', sub='"Frozen for a month"'), au={'tension': 1, 'hit': .9})
V("Imagine a family that put the month's food money in. They are waiting to get help. Now the button does nothing.", 'home', 'night', (960, 760, 1.4, 1.6, 0, 0), [SAVER(760, 1000, 1.0, 'sit', 0, 'fear'), PX(1160, 1000, .9, 'stand', 1, 'fear', v=4)], au={'tension': .8, 'hb': .5})
V("MMM's administrator told members there was nothing to fear. When everything calms down, he wrote, this measure will be canceled.", 'card', card=C(t='quote', q='When everything calms down, this measure will be canceled.', who='— MMM administrator to members, December 2016 (CNN)'), au={'tension': .7, 'hit': .4})
V("Some members believed it. One told CNN that MMM was not going anywhere.", 'street', 'night', (960, 600, 1.0, 1.15, 0, 0), CROWD[2:6], au={'mystery': .6})
V("Panic spread across social media. People who had borrowed to join now owed money they could not get back.", 'street', 'red', (960, 600, 1.0, 1.25, 0, 0, 3), SCARED, fx=['crowdq'], au={'tension': 1, 'crowdpanic': .5})
V("It got so serious that Lagos State's emergency agency asked people to call its helpline if they saw anyone in crisis.", 'card', card=F3('DECEMBER 14, 2016', [['LAGOS', 'Emergency agency (LASEMA)'], ['HELP', 'Asks public to report anyone in crisis'], ['ONE DAY', 'After the freeze']]), au={'sad': .7, 'hit': .4})
V("MMM said it would be back in January. And on January thirteenth, 2017, it did reopen.", 'card', card=C(t='timeline', title='THE FREEZE', items=[['DEC 13', 'Mavros frozen'], ['DEC 14', 'Lagos crisis warning'], ['JAN 13', 'MMM reopens']], hi=2), au={'tension': .6, 'pops': 1})
V("But the new rules were different. Payouts went first to people it called the poor and economically disadvantaged.", 'office', 'dim', fc_=fc(MAV(960, 1000, 1.0, 'stand', 0, 'det'), 2.2, 2.4), au={'mystery': .7})
V("In February, MMM froze all bonuses from 2016, and stopped the old Mavros from growing. That thirty percent was gone.", 'card', card=F3('FEBRUARY 2017', [['FROZEN', 'All 2016 bonuses'], ['STOPPED', 'Growth of 2016 Mavros'], ['30%', 'No longer growing']]), au={'tension': .9, 'hit': .7})
V("The scheme stumbled again in August, and again in October 2017, when a top organiser said there was no more provide help in the system.", 'street', 'red', (960, 600, 1.0, 1.2, 0, 0, 2), SCARED[2:7], au={'tension': .9})
V("No new money coming in. That meant no money going out.", 'vault', 'red', (960, 560, 1.0, 1.25, 0, 0, 2), au={'tension': 1, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 5 — WHERE THE MONEY WENT =================
CH(5, 'WHERE THE MONEY WENT')
V("Years later, one Nigerian told TheCable he lost three hundred thousand naira. His friend's mother, he said, lost three million.", 'card', card=C(t='compare', title='TWO LOSSES (THECABLE)', a=['HIM', 300000], b=["FRIEND'S MOTHER", 3000000], cur='N', bcol='#c8392f', note='Naira; as told to TheCable'), au={'sad': .7, 'hit': .5})
V("For the people inside, the question was no longer about profit. It was about getting back what they put in.", 'home', 'night', fc_=fc(SAVER(960, 1000, 1.0, 'sit', 0, 'sad'), 2.2, 2.4), au={'sad': .7})
V("So how much was lost? Nigeria's deposit insurer, the NDIC, gave an estimate.", 'bankext', 'dim', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .8})
V("About three million Nigerians, it said, lost around eighteen billion naira.", 'card', card=C(t='bignum', v=18e9, cur='N', label='ESTIMATED LOSSES · NAIRA', sub='NDIC estimate (via ICIR, Premium Times)'), au={'tension': 1, 'hit': .9})
V("In dollars, reports put that at roughly fifty to sixty million.", 'card', card=C(t='bignum', v=6e7, cur='$', label='ROUGHLY, IN US DOLLARS', sub='Quartz: ~$50M · Wikipedia: ~$60M (March 2017 rate)'), au={'tension': .8, 'hit': .6})
V("And remember Mavrodi's letter. The money did not fly to Moscow. Mostly, it moved from one member's account to another's.", 'card', card=C(t='flow', title='WHERE IT WENT', nodes=['Newer members paid in', 'Earlier members got paid', 'Last members left holding Mavros'], endRed=1, note='How MMM moved money (CNN)'), au={'mystery': .8, 'pops': 1})
V("Those who got in early, and got out early, made money. The people who joined last paid for them.", 'street', 'dim', (960, 600, 1.0, 1.15, 0, 0), [SAVER(600, 1000, .9, 'stand', 0, 'soft'), PX(1300, 1000, .9, 'stand', 1, 'sad', v=5)], au={'sad': .6})
V("And copies spread fast. Hundreds of copycat schemes appeared in early 2017, some promising even more.", 'card', card=F3('THE COPYCATS · 2017', [['100s', 'Of similar schemes'], ['UP TO 200%', 'Returns some promised'], ['SAME', 'New money pays old']]), au={'tension': .7, 'pops': 1})
V("Different names. Different websites. The same machine underneath.", 'street', 'dim', (960, 600, 1.0, 1.2, 0, 0), CROWD[1:6], au={'mystery': .7})
V("Then, on March twenty-sixth, 2018, Sergei Mavrodi died in a Moscow hospital. He was sixty-two. Russian media reported a heart attack.", 'skyline', 'night', (960, 700, 1.0, 1.2, 0, 0), au={'sad': .6, 'mystery': .6})
V("MMM Nigeria's website said that going on without him was impossible, and made no sense.", 'card', card=C(t='quote', q='Impossible and makes no sense.', who="— MMM Nigeria website, after Mavrodi's death, 2018 (Quartz)"), au={'mystery': .7, 'hit': .5})
V("When CNN reported on the freeze, Nigeria had not even made MMM officially a crime. Many members never got their money back.", 'home', 'night', fc_=fc(SAVER(960, 1000, 1.0, 'sit', 0, 'sad'), 2.2, 2.4), au={'sad': .8})
V("And the strangest part? MMM had told them. A scheme that produces nothing, in its founder's own words.", 'office', 'night', fc_=fc(MAV(960, 1000, 1.0, 'stand', 0, 'det'), 2.3, 2.6), au={'mystery': 1, 'drop_after': 1}, gap=.9)

# ================= LESSONS / OUTRO =================
V("So what can you take from the scheme millions of Nigerians joined?", 'street', 'night', (960, 600, 1.0, 1.15, 0, 0), CROWD[2:6], au={'mystery': .8})
V("Lesson one. Guaranteed high returns are the biggest red flag in money. Thirty percent a month is not normal anywhere.", 'card', card=F3('3 LESSONS FROM MMM', [['1', 'Guaranteed high returns = red flag']]), au={'warm': .6, 'pops': 1})
V("Lesson two. Ask where the profit comes from. If the only answer is new people joining, it is a Ponzi scheme.", 'card', card=F3('3 LESSONS FROM MMM', [['1', 'Guaranteed high returns = red flag'], ['2', 'No real profit? It is a Ponzi']]), au={'warm': .6, 'pops': 1})
V("And lesson three. Check the regulator. Nigeria's SEC had warned about MMM months before the freeze.", 'card', card=F3('3 LESSONS FROM MMM', [['1', 'Guaranteed high returns = red flag'], ['2', 'No real profit? It is a Ponzi'], ['3', 'Check regulator warnings first']]), au={'warm': .6, 'pops': 1})
V("MMM called itself people helping people. In the end, the last people in were the ones who paid.", 'street', 'night', (960, 600, 1.0, 1.35, 0, 0), SCARED[2:6], au={'mystery': .9, 'sad': .5}, gap=.8)
V("If you want more true stories about money and the people who lose it, subscribe to Dray x finance. And tell me in the comments: did you, or someone you know, join MMM?", 'skyline', 'night', (960, 600, 1.0, 1.1, 0, 0), au={'warm': .6, 'endtail5': 1}, gap=1.2)
CARD(C(t='sources', lines=['CNN, "MMM Ponzi scheme Nigeria", Dec 14, 2016', 'ICIR Nigeria (2018); Quartz Africa (2016, 2018); TheCable', 'Nigeria SEC public alert, Aug 2016 (via Nairametrics); Pulse.ng', 'AP/Fox Business, RFE/RL, Meduza on Mavrodi (Mar 2018)', 'Wikipedia: MMM Global, MMM, Sergei Mavrodi (pointers)']), 4.0, {'warm': .4})
CARD(C(t='blackend'), 1.5, {'silence': 1})
