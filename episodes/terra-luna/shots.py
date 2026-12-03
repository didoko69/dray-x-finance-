# Dray x finance — "How $40 Billion Vanished in One Week (Terra Luna)"
# Sources: see sources.md in this folder.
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
KWON = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=0, **k)
JUDGE = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=2, **k)
SAVER = lambda x, y=1000, s=1, p='stand', f=0, e='soft', **k: PX(x, y, s, p, f, e, v=1, **k)
CROWD = [PX(450 + i * 260, 1000, .85, 'stand', i % 2, 'fear', v=i % 3) for i in range(6)]
TRADERS = [SU(500 + i * 220, 1000, .85, 'stand', i % 2, 'fear', v=(i + 1) % 5) for i in range(5)]
F3 = lambda title, rows: C(t='facts', title=title, rows=rows)

# ================= COLD OPEN =================
V("In May 2022, more than forty billion dollars of investor money vanished. It took about a week.", 'card', card=C(t='bignum', v=4e10, cur='$', label='INVESTOR LOSSES · TERRA LUNA', sub='US Department of Justice: "over $40 billion"'), au={'tension': .8, 'hit': .8}, gap=.1)
V("And it all sat on a coin that was promised to be worth exactly one dollar. Always.", 'phonecrash', 'dim', (900, 540, 1.0, 1.25, 0, 0, 2), [SAVER(1380, 1000, 1.1, 'stand', 1, 'fear')], au={'tension': .9, 'alarm': .3})
V("So what happened to Terra Luna? How does a dollar coin fall to twelve cents?", 'card', card=C(t='chart', title='UST · A "STABLE" DOLLAR COIN', pts=[['PROMISE', 1], ['MAY 9', .61], ['MAY 10', .30], ['MAY 17', .12]], color='down', cur='$', note='The Block, TIME'), au={'tension': .9, 'hit': .6})
V("Three questions. How did the coin really work? Who saw the cracks? And where is the man behind it today?", 'card', card=F3('3 QUESTIONS', [['1', 'How did the "stable" coin work?'], ['2', 'Who saw the cracks first?'], ['3', 'Where is its creator now?']]), au={'tension': .7, 'pops': 1})
V("His name is Do Kwon. In December 2025, a New York judge sentenced him to fifteen years in prison.", 'court', 'dim', fc_=fc(KWON(960, 1000, 1.0, 'stand', 0, 'sad'), 2.2, 2.5), hl='DO KWON · TERRAFORM LABS', au={'mystery': .9, 'tension': .6, 'drop_after': 1}, gap=.6)
CARD(C(t='title', a='TERRA LUNA'), 2.0, {'hit': 1, 'drop': 1})

# ================= CHAPTER 1 — A DOLLAR MADE OF CODE =================
CH(1, 'A DOLLAR MADE OF CODE')
V("Most dollar coins in crypto are called stablecoins. The idea is simple: one coin, always worth one dollar.", 'phoneup', 'day', (960, 540, 1.0, 1.12, 0, 0), [SAVER(1380, 1000, 1.1, 'stand', 1, 'soft')], au={'warm': .5, 'mystery': .4})
V("Many of them hold real dollars, or bonds, in a bank to back each coin. Terra's coin, called UST, did something different.", 'office', 'day', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .6})
V("It was an algorithmic stablecoin. TIME magazine put it this way: it relied on code, constant trading, and sheer belief.", 'card', card=C(t='quote', q='It relies upon code, constant market activity, and sheer belief.', who='— TIME, May 2022, on UST'), au={'mystery': .7, 'hit': .5})
V("UST had a twin, a second coin called LUNA. And the two were tied together by one rule.", 'lunanight', 'night', (960, 500, 1.0, 1.15, 0, 0), au={'mystery': .8})
V("One UST could always be swapped for one dollar's worth of LUNA. And one dollar of LUNA could always become one UST.", 'card', card=C(t='flow', title='THE ONE RULE', nodes=['1 UST', 'swap', '$1 worth of LUNA', 'and back again'], note='US Department of Justice'), au={'mystery': .7, 'pops': 1})
V("So if UST dropped to ninety cents, traders could buy it cheap, swap it for a dollar of LUNA, and keep ten cents.", 'card', card=C(t='flow', title='WHEN UST FALLS TO 90¢', nodes=['Buy 1 UST for 90¢', 'Swap for $1 of LUNA', 'Sell the LUNA', 'Keep 10¢ profit'], note='Example from The Block, May 2022'), au={'mystery': .6, 'pops': 1})
V("That buying was supposed to push UST back up to a dollar. No bank. No vault. Just traders chasing a profit.", 'tradefloor', 'day', (960, 520, 1.0, 1.12, 0, 0), fx=['greentick'], au={'warm': .4, 'tension': .4})
V("Think of a seesaw. As long as people believe in LUNA, the seesaw stays level. But what happens if they stop?", 'lunanight', 'night', (1400, 360, 1.3, 1.6, 0, 0), au={'mystery': .9, 'tension': .5})
V("Then every swap creates more LUNA, which pushes LUNA down, which makes people trust UST even less.", 'card', card=C(t='flow', title='THE DEATH SPIRAL', nodes=['UST falls', 'People swap for LUNA', 'New LUNA floods market', 'LUNA crashes'], endRed=1, note='Simplified'), au={'tension': .9, 'pops': 1})
V("Critics called that a death spiral. But in 2021, almost nobody was listening. Because UST came with a very sweet deal.", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .8, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 2 — TWENTY PERCENT =================
CH(2, 'TWENTY PERCENT')
V("The deal was a platform called Anchor. Deposit your UST there, and it paid a yield of around twenty percent a year.", 'phoneup', 'day', (960, 540, 1.0, 1.15, 0, 0), [SAVER(1380, 1000, 1.1, 'point', 1, 'soft')], au={'warm': .6, 'pops': .4})
V("That was far more than almost any normal savings account paid at the time. On a dollar coin that was supposed to be as safe as cash.", 'card', card=F3('ANCHOR PROTOCOL', [['19.5%', 'Yield on UST deposits (The Block)'], ['~20%', 'As reported by TIME'], ['$1', 'The coin you deposited']]), au={'warm': .5, 'hit': .5})
V("Where did that money come from? The Block reported that Anchor was on pace to drain its own reserve within two months. According to TIME, Terra's team compared the high rate to a marketing cost.", 'boardroom', 'day', (960, 520, 1.0, 1.15, 0, 0), [KWON(500, 1000, .95, 'sit', 0, 'det'), SU(1420, 1000, .95, 'sit', 1, 'soft', v=3)], au={'mystery': .7, 'tension': .4})
V("TIME reported that investors bought UST mainly for one reason: to earn that yield.", 'home', 'day', (960, 560, 1.0, 1.15, 0, 0), au={'warm': .5})
V("Imagine you are a young office worker in Seoul. You move your savings into UST. Every morning, the number in the app gets a little bigger.", 'home', 'day', fc_=fc(SAVER(960, 1000, 1.0, 'hold', 0, 'soft'), 2.1, 2.3), au={'warm': .6})
V("It feels as safe as a bank. After all, the coin is a dollar. That is the whole point.", 'phoneup', 'day', (960, 540, 1.1, 1.25, 0, 0), au={'warm': .5, 'mystery': .3})
V("Behind the app was Terraform Labs, a company co-founded by a Stanford graduate from South Korea named Do Kwon.", 'office', 'day', fc_=fc(KWON(960, 1000, 1.0, 'stand', 0, 'det'), 2.2), au={'warm': .4, 'mystery': .4})
V("He was born in Seoul in 1991. By 2022, at thirty, he was running one of the most talked-about projects in crypto.", 'skyline', 'day', (960, 700, 1.0, 1.12, 0, 0), [KWON(960, 1000, 1.0, 'stand', 0, 'soft')], au={'warm': .4})
V("Kwon was confident and loud online. His fans called themselves the Lunatics.", 'tvstudio', 'day', (960, 560, 1.0, 1.12, 0, 0), [KWON(960, 1000, 1.0, 'point', 0, 'det')], fx=['flashbulbs'], au={'warm': .5, 'crowdpanic': .1})
V("LUNA's price rose to about one hundred and sixteen dollars in April 2022.", 'card', card=C(t='bignum', v=116, cur='$', label='LUNA PRICE · APRIL 2022 PEAK', sub='TIME'), au={'warm': .6, 'hit': .6})
V("At its peak that spring, UST and LUNA together were worth more than fifty billion dollars.", 'card', card=C(t='bignum', v=5e10, cur='$', label='UST + LUNA · PEAK VALUE · SPRING 2022', sub='US Department of Justice: "exceeded $50 billion"'), au={'warm': .6, 'hit': .7})
V("To protect the peg, a foundation linked to Terra, the Luna Foundation Guard, started buying billions of dollars of bitcoin as a reserve.", 'card', card=C(t='chart', title='LUNA FOUNDATION GUARD RESERVE (REPORTED)', pts=[['FEB 2022', 1e9], ['MARCH', 2.2e9], ['MAY 5', 3.5e9]], color='up', cur='$', note='The Block, May 2022'), au={'warm': .5, 'pops': .6})
V("It looked like a safety net. But there was something the public did not know. The peg had already broken once.", 'office', 'night', fc_=fc(KWON(960, 1000, 1.0, 'stand', 0, 'det'), 2.4, 2.7), au={'mystery': 1, 'tension': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 3 — THE SECRET RESCUE =================
CH(3, 'THE SECRET RESCUE')
V("May 2021. One year before the crash, UST slipped. According to the Justice Department, it fell below ninety-two cents.", 'phonecrash', 'dim', (900, 540, 1.0, 1.2, 0, 0), au={'tension': .8, 'tick': .4})
V("Then it climbed back to a dollar. To the outside world, it looked like the system had healed itself.", 'card', card=C(t='chart', title='UST · MAY 2021', pts=[['BEFORE', 1], ['THE DROP', .92], ['AFTER', 1]], color='up', cur='$', note='Below 92 cents, per the US Department of Justice'), au={'mystery': .7, 'pops': .5})
V("Prosecutors later said that is not what happened.", 'court', 'dim', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .8, 'hit': .4})
V("They said Kwon made a deal with a high-frequency trading firm, which bought millions of dollars of UST to push the price back up.", 'card', card=C(t='flow', title='MAY 2021 · WHAT PROSECUTORS SAID', nodes=['UST falls below 92¢', 'Kwon makes a deal', 'Trading firm buys UST', 'Peg comes back'], note='US Department of Justice; the firm is not named in the release'), au={'tension': .8, 'pops': 1})
V("In other words, the algorithm had not saved the dollar. People had. And investors were misled about it, prosecutors said.", 'tradefloor', 'dim', (960, 500, 1.0, 1.2, 0, 0), TRADERS[:3], au={'tension': .8})
V("Prosecutors also said that Kwon misused hundreds of millions of dollars from the Luna Foundation Guard, the very fund meant to protect the peg.", 'vault', 'dim', (960, 560, 1.0, 1.2, 0, 0), au={'tension': .8, 'mystery': .5})
V("None of this was public in 2021. The belief survived. And over the next year, the UST market grew about nine times larger.", 'card', card=C(t='compare', title='SIZE OF THE UST MARKET', a=['MAY 2021', 1], b=['MAY 2022', 9], fmt='raw', unit='×', bcol='#c8392f', note='US Department of Justice'), au={'tension': .7, 'hit': .5})
V("So when the next crack came, it would hit a much bigger dam. With many more people standing behind it.", 'lunanight', 'night', (960, 700, 1.0, 1.2, 0, 0), CROWD, au={'tension': .9, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 4 — ONE WEEK IN MAY =================
CH(4, 'ONE WEEK IN MAY')
V("Saturday, the seventh of May, 2022. Large amounts of UST are sold. Why exactly is still debated.", 'phonecrash', 'night', (900, 540, 1.0, 1.2, 0, 0), au={'tension': .8, 'tick': .5})
V("The coin slips below one dollar. And this time, people remember that a dollar coin should never slip.", 'home', 'night', fc_=fc(SAVER(960, 1000, 1.0, 'hold', 0, 'fear'), 2.2, 2.5), au={'tension': .9})
V("It is a bank run. Think of a party with ten coats in the cloakroom, and everyone suddenly wanting theirs at once.", 'bankext', 'dim', (960, 600, 1.0, 1.15, 0, 0), CROWD, fx=['crowdq'], au={'tension': .9, 'crowdpanic': .4})
V("On a normal day, the fix should have kicked in. Traders should have bought the cheap UST. But this time, too many people wanted out, too fast.", 'tradefloor', 'dim', (960, 520, 1.0, 1.15, 0, 0), TRADERS, fx=['redtick'], au={'tension': .9, 'tick': .5})
V("Monday the ninth. UST falls as low as sixty-one cents. The Luna Foundation Guard says it will lend one and a half billion dollars to defend the peg.", 'card', card=C(t='headline', paper='MARKET WATCH DAILY', date='MAY 9, 2022', h='"STABLE" DOLLAR COIN FALLS TO 61 CENTS', sub='Foundation moves $1.5 billion to defend the peg'), au={'tension': .9, 'hit': .7})
V("Tuesday the tenth. Binance, the world's biggest crypto exchange, pauses LUNA and UST withdrawals. By night, UST is near thirty cents.", 'tradefloor', 'red', (960, 520, 1.0, 1.2, 0, 0, 3), TRADERS, fx=['redtick'], au={'tension': 1, 'alarm': .5})
V("Now the seesaw breaks. Every UST swapped out creates brand new LUNA. Billions of new tokens flood the market.", 'card', card=C(t='flow', title='THE SPIRAL, FOR REAL', nodes=['Panic selling UST', 'Swapped for new LUNA', 'LUNA supply explodes', 'LUNA price collapses'], endRed=1, note='CFI, DeFiLlama'), au={'tension': 1, 'pops': 1})
V("A week earlier, LUNA had traded at eighty-four dollars. By Wednesday, it was around one dollar and twenty-five cents.", 'card', card=C(t='chart', title='LUNA PRICE, MAY 2022', pts=[['A WEEK EARLIER', 84], ['MAY 11', 1.25]], color='down', cur='$', note='The Block, May 11, 2022'), au={'tension': 1, 'hit': .8})
V("On Thursday it hit a low of less than one tenth of a cent. The Terra blockchain itself was halted.", 'lunanight', 'red', (1500, 300, 1.4, 1.9, 0, 0, 3), au={'tension': 1, 'hit': .8})
V("The bitcoin reserve did not save it. TIME reported the foundation deployed more than three billion dollars. It was not enough.", 'vault', 'dim', (960, 560, 1.0, 1.2, 0, 0), au={'sad': .6, 'tension': .7})
V("The panic spread. TIME reported that more than four hundred billion dollars was wiped off the whole crypto market.", 'card', card=C(t='bignum', v=4e11, cur='$', label='WHOLE CRYPTO MARKET · WIPED OUT', sub='TIME, May 17, 2022'), au={'tension': .9, 'hit': .8})
V("By the seventeenth of May, UST was worth about twelve cents. LUNA was worth fractions of a penny.", 'card', card=F3('MAY 17, 2022', [['12¢', 'UST, the "one dollar" coin'], ['< 1¢', 'LUNA, $116 a month earlier'], ['$40B+', 'Investor losses (DOJ)']]), au={'tension': .8, 'hit': .6})
V("And the office worker with savings in the app? Korean authorities later estimated about two hundred thousand victims in South Korea alone.", 'home', 'night', fc_=fc(SAVER(960, 1000, 1.0, 'sit', 0, 'sad'), 2.2, 2.4), au={'sad': .9, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 5 — THE RUNAWAY =================
CH(5, 'THE RUNAWAY')
V("After the crash, the questions turned to one man. Prosecutors in Seoul got a warrant for Do Kwon's arrest in September 2022.", 'skyline', 'night', (960, 800, 1.3, 1.5, 0, 0), [KWON(960, 1080, 1.4, 'stand', 1, 'det')], au={'mystery': 1, 'tension': .6})
V("In a recorded call that August, US prosecutors said, Kwon said he was pretty comfortable he would not be extradited.", 'card', card=C(t='quote', q='"Pretty comfortable" he would not be extradited.', who='— Do Kwon, August 2022 call, as quoted by the US Department of Justice'), au={'tension': .8, 'hit': .5})
V("Then, on the twenty-third of March, 2023, police in Montenegro stopped him at the airport in Podgorica.", 'skyline', 'night', (960, 700, 1.0, 1.15, 0, 0), [KWON(960, 1000, 1.1, 'stand', 0, 'fear')], au={'tension': .9, 'hit': .6})
V("He was trying to fly to Dubai on falsified Costa Rican travel documents. He served four months in Montenegro for forged papers.", 'card', card=F3('MONTENEGRO, 2023', [['MAR 23', 'Stopped at Podgorica airport'], ['Dubai', 'Destination'], ['4 months', 'Sentence for forged documents']]), au={'tension': .8, 'pops': 1})
V("Then came a long fight over where he would be tried, South Korea or the United States. Courts in Montenegro went back and forth for more than a year.", 'court', 'dim', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .6, 'mystery': .5})
V("The answer came on New Year's Eve 2024. He was extradited to New York.", 'card', card=C(t='timeline', title='THE ROAD TO NEW YORK', items=[['MAY 2022', 'The crash'], ['MAR 2023', 'Arrested in Montenegro'], ['DEC 2024', 'Extradited to the US'], ['AUG 2025', 'Pleads guilty'], ['DEC 2025', '15 years']], hi=2), au={'tension': .8, 'hit': .6})
V("Meanwhile, Terraform Labs filed for bankruptcy in January 2024. And in April, a jury in an SEC civil case found Kwon and the company liable.", 'court', 'day', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .7})
V("In August 2025, Kwon pleaded guilty to two fraud charges, and agreed to forfeit more than nineteen million dollars.", 'court', 'day', fc_=fc(KWON(960, 1000, 1.0, 'stand', 0, 'sad'), 2.2, 2.5), au={'tension': .8, 'hit': .5})
V("At sentencing, the court received three hundred and fifteen letters from victims. Prosecutors asked for twelve years.", 'card', card=C(t='compare', title='DECEMBER 11, 2025', a=['PROSECUTORS ASKED', 12], b=['JUDGE GAVE', 15], fmt='raw', unit=' YRS', note='Judge Paul A. Engelmayer · 315 victim letters'), au={'tension': .9, 'hit': .6})
V("The US Attorney, Jay Clayton, said Kwon devised elaborate schemes to mislead investors and inflate the value of Terraform's coins for his own benefit.", 'card', card=C(t='quote', q='Elaborate schemes to mislead investors and inflate the value of Terraform\'s cryptocurrencies.', who='— US Attorney Jay Clayton, Dec 2025'), au={'tension': .8, 'hit': .5})
V("Judge Paul Engelmayer gave him more than prosecutors asked for. Fifteen years in prison.", 'court', 'dim', fc_=fc(JUDGE(960, 1000, 1.0, 'stand', 0, 'det'), 2.2), hl='JUDGE PAUL A. ENGELMAYER', au={'tension': 1, 'hit': 1})
V("As of our research today, he is serving that sentence in the United States. We found no report of a transfer.", 'prison', 'dim', (960, 560, 1.0, 1.12, 0, 0), [KWON(960, 1000, 1.0, 'stand', 0, 'sad')], au={'sad': .6, 'tension': .5})
V("Under his plea deal, he may ask to be moved to South Korea after half his sentence. There, he could face a second trial.", 'card', card=F3('WHAT COULD COME NEXT', [['7.5 yrs', 'Can then ask to transfer to Korea'], ['Korea', 'Separate charges pending'], ['30+ yrs', 'Possible, a Seoul prosecutor said']]), au={'tension': .8, 'pops': 1})
V("A Korean prosecutor said a guilty verdict there could mean more than thirty years. For the victims, most of the money is simply gone.", 'skyline', 'night', (960, 700, 1.0, 1.1, 0, 0), au={'mystery': .8, 'drop_after': 1}, gap=.9)

# ================= LESSONS / OUTRO =================
V("So what can you take from a dollar coin that fell to twelve cents?", 'phonecrash', 'night', (900, 540, 1.0, 1.15, 0, 0), au={'mystery': .8})
V("Lesson one. Ask what is really behind a promise. A dollar is only as safe as whatever backs it.", 'card', card=F3('3 LESSONS FROM TERRA LUNA', [['1', 'Ask what really backs a promise']]), au={'warm': .6, 'pops': 1})
V("Lesson two. A yield far above everyone else's is a question, not a gift. Somebody has to pay it. Ask who.", 'card', card=F3('3 LESSONS FROM TERRA LUNA', [['1', 'Ask what really backs a promise'], ['2', 'A huge yield is a question']]), au={'warm': .6, 'pops': 1})
V("And lesson three. Systems that only work while people believe can stop working all at once. Never put money you need into one.", 'card', card=F3('3 LESSONS FROM TERRA LUNA', [['1', 'Ask what really backs a promise'], ['2', 'A huge yield is a question'], ['3', "Belief isn't a safety net"]]), au={'warm': .6, 'pops': 1})
V("Terra promised a dollar that could never fall. In one week, more than forty billion dollars proved that promise wrong.", 'lunanight', 'night', (1500, 300, 1.0, 1.5, 0, 0), au={'mystery': .9, 'sad': .5}, gap=.8)
V("If you want more true stories about money and the people who lose it, subscribe to Dray x finance. And tell me in the comments: would you have taken the twenty percent?", 'skyline', 'night', (960, 700, 1.0, 1.1, 0, 0), au={'warm': .6, 'endtail5': 1}, gap=1.2)
CARD(C(t='sources', lines=['US Department of Justice (SDNY), sentencing release, Dec 11, 2025', 'TIME, "The Terra UST crash", May 17, 2022', 'The Block, "Terra, Luna and UST: how we got here", May 2022', 'Decrypt, Dec 2025; Corporate Finance Institute, Oct 2022', 'DeFiLlama wiki; Wikipedia (pointer)']), 4.0, {'warm': .4})
CARD(C(t='blackend'), 1.5, {'silence': 1})
