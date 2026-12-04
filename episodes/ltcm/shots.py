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
MERI = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=0, **k)
SCHOLES = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=1, **k)
MERTON = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=3, **k)
FED = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=2, **k)
SAVER = lambda x, y=1000, s=1, p='stand', f=0, e='soft', **k: PX(x, y, s, p, f, e, v=1, **k)
BANKERS = [SU(420 + i * 270, 1000, .85, 'sit' if i % 2 else 'stand', i % 2, 'fear', v=(i + 1) % 5) for i in range(5)]
TRADERS = [SU(500 + i * 220, 1000, .85, 'stand', i % 2, 'fear', v=(i + 2) % 5) for i in range(5)]
F3 = lambda title, rows: C(t='facts', title=title, rows=rows)

# ================= COLD OPEN =================
V("In 1998, a hedge fund run with two Nobel Prize winners lost four point six billion dollars. In about four months.", 'card', card=C(t='bignum', v=4.6e9, cur='$', label='LOST IN ABOUT FOUR MONTHS · 1998', sub='Long-Term Capital Management (TIME)'), au={'tension': .8, 'hit': .8}, gap=.1)
V("Its bets were so big that America's central bank called Wall Street's top bankers into one room to deal with it.", 'boardroom', 'dim', (960, 540, 1.0, 1.25, 0, 0, 2), BANKERS, au={'tension': .9, 'hit': .4})
V("So what happened to Long-Term Capital Management? How do the smartest people in finance nearly break Wall Street?", 'wallst', 'night', (960, 600, 1.0, 1.3, 0, 0), au={'tension': .9, 'mystery': .6})
V("Three questions. What was the genius plan? What went wrong? And who paid to clean it up?", 'card', card=F3('3 QUESTIONS', [['1', 'What was the genius plan?'], ['2', 'What went so wrong?'], ['3', 'Who paid to clean it up?']]), au={'tension': .7, 'pops': 1})
V("The answers start with a famous bond trader, and a Nobel Prize won just eleven months before the crash.", 'tradefloor', 'dim', fc_=fc(MERI(960, 1000, 1.0, 'stand', 0, 'det'), 2.2, 2.5), au={'mystery': .9, 'tension': .6, 'drop_after': 1}, gap=.6)
CARD(C(t='title', a='LONG-TERM CAPITAL'), 2.0, {'hit': 1, 'drop': 1})

# ================= CHAPTER 1 — THE DREAM TEAM =================
CH(1, 'THE DREAM TEAM')
V("His name was John Meriwether. He had been vice chairman of Salomon Brothers, one of Wall Street's big bond houses.", 'tradefloor', 'day', fc_=fc(MERI(960, 1000, 1.0, 'stand', 0, 'det'), 2.2), hl='JOHN MERIWETHER · FOUNDER', au={'warm': .5, 'mystery': .4})
V("In February 1994, he launched his own fund. He called it Long-Term Capital Management. Wall Street called it LTCM.", 'office', 'day', (960, 600, 1.0, 1.15, 0, 0), [MERI(960, 1000, 1.0, 'point', 0, 'det')], au={'warm': .5})
V("He brought star traders with him. And he brought two of the most famous professors in finance.", 'boardroom', 'day', (960, 540, 1.0, 1.12, 0, 0), [MERI(700, 1000, .95, 'stand', 0, 'det'), SCHOLES(1000, 1000, .95, 'stand', 1, 'soft'), MERTON(1300, 1000, .95, 'stand', 1, 'soft')], au={'warm': .5})
V("Myron Scholes and Robert Merton had helped create the math that Wall Street still uses to price options.", 'office', 'day', fc_=fc(SCHOLES(820, 1000, 1.0, 'stand', 0, 'soft'), 1.6, 1.75, dx=150), actors=[MERTON(1120, 1000, 1.0, 'stand', 1, 'soft')], hl='MYRON SCHOLES · ROBERT MERTON', au={'warm': .5, 'mystery': .3})
V("Investors lined up. The fund started trading with just over one billion dollars.", 'card', card=C(t='bignum', v=1.01e9, cur='$', label='STARTING CAPITAL · FEBRUARY 1994', sub='"Just over $1.01 billion"'), au={'warm': .6, 'hit': .6})
V("Another partner, David Mullins, had been vice chairman of the Federal Reserve. Traders, professors, a central banker. People called it a dream team.", 'boardroom', 'day', (960, 540, 1.0, 1.15, 0, 0), [MERI(700, 1000, .95, 'stand', 0, 'det'), SU(1000, 1000, .95, 'stand', 1, 'soft', v=4), SCHOLES(1300, 1000, .95, 'stand', 1, 'soft')], au={'warm': .5})
V("So what was the plan? It sounds almost boring.", 'desk', 'day', (960, 560, 1.0, 1.15, 0, 0), [MERI(960, 1000, 1.0, 'sit', 0, 'det')], au={'mystery': .6})
V("Imagine two almost identical bonds. One costs a little more than the other. Over time, that small gap should close.", 'card', card=C(t='flow', title='THE BASIC BET', nodes=['Two near-identical bonds', 'Buy the cheaper one', 'Sell the pricier one', 'Wait for the gap to close'], note='Simplified'), au={'mystery': .6, 'pops': 1})
V("LTCM bet on thousands of tiny gaps like that. Each one paid very little. So to make real money, it borrowed. A lot.", 'tradefloor', 'day', (960, 520, 1.0, 1.15, 0, 0), TRADERS, fx=['greentick'], au={'warm': .4, 'tension': .4})
V("And for four years, it worked beautifully.", 'card', card=C(t='chart', title='LTCM ANNUAL RETURNS', pts=[['1994', 20], ['1995', 43], ['1996', 41], ['1997', 17]], color='up', fmt='raw', unit='%', note='Federal Reserve History'), au={'warm': .7, 'hit': .5})
V("Forty-three percent in 1995. Forty-one percent in 1996. Then, in October 1997, came the biggest prize of all.", 'tvstudio', 'day', (960, 560, 1.0, 1.12, 0, 0), [SCHOLES(760, 1000, 1.0, 'stand', 0, 'soft'), MERTON(1160, 1000, 1.0, 'stand', 1, 'soft')], fx=['flashbulbs'], au={'warm': .6, 'crowdpanic': .1})
V("Scholes and Merton won the Nobel Prize in Economics. Their work was on how to value risk.", 'card', card=F3('OCTOBER 14, 1997', [['NOBEL', 'Economics prize'], ['2', 'LTCM partners honoured'], ['RISK', 'Their field: valuing derivatives']]), au={'warm': .7, 'hit': .6})
V("The people who understood risk best in the world were running this fund. What could go wrong?", 'office', 'night', fc_=fc(MERI(960, 1000, 1.0, 'stand', 0, 'det'), 2.4, 2.7), au={'mystery': 1, 'tension': .6, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 2 — THIRTY TO ONE =================
CH(2, 'THIRTY TO ONE')
V("By the end of 1997, the easy gaps were getting harder to find. Other funds were copying the same trades.", 'tradefloor', 'dim', (960, 520, 1.0, 1.15, 0, 0), TRADERS[:3], au={'mystery': .7})
V("So LTCM did something unusual. It gave about two point seven billion dollars back to its own investors.", 'card', card=C(t='bignum', v=2.7e9, cur='$', label='HANDED BACK TO INVESTORS · LATE 1997', sub='Harvard Magazine; Wikipedia'), au={'mystery': .6, 'hit': .6})
V("But it did not shrink its bets. Less money of its own, same giant positions. That meant even more borrowing.", 'vault', 'dim', (960, 560, 1.0, 1.2, 0, 0), au={'tension': .7})
V("According to Federal Reserve History, LTCM held about thirty dollars of debt for every one dollar of its own capital.", 'card', card=C(t='compare', title='LTCM, END OF 1997', a=['OWN MONEY', 1], b=['BORROWED', 30], cur='$', bcol='#c8392f', note='Federal Reserve History; Congressional Research Service'), au={'tension': .8, 'hit': .6})
V("Banks were happy to lend. With the money, LTCM built a bond position of about one hundred billion dollars.", 'card', card=C(t='bignum', v=1e11, cur='$', label='LTCM SECURITIES POSITION · 1998', sub='Congressional Research Service'), au={'tension': .7, 'hit': .6})
V("Think of buying a house with a tiny deposit. If the house drops just a little in value, your whole deposit is gone.", 'home', 'day', fc_=fc(SAVER(960, 1000, 1.0, 'stand', 0, 'soft'), 2.1, 2.3), au={'warm': .4, 'tension': .4})
V("At thirty to one, a loss of a little over three percent on everything it held would wipe out all of LTCM's own money.", 'card', card=C(t='flow', title='THE MATH OF 30 TO 1', nodes=['$31 of bets', '$30 borrowed, $1 own', 'Bets fall ~3.3%', 'Own money: $0'], endRed=1, note='Simple arithmetic'), au={'tension': .9, 'pops': 1})
V("And that was only the simple part. Its futures and derivatives contracts had a face value of more than a trillion dollars.", 'card', card=C(t='bignum', v=1e12, cur='$', label='DERIVATIVES · FACE (NOTIONAL) VALUE', sub='Congressional Research Service: "over a trillion dollars"'), au={'tension': .9, 'hit': .8})
V("Critics later compared the strategy to picking up nickels in front of a bulldozer. Small, steady profits. With a huge risk hidden in front.", 'wallst', 'dim', (960, 600, 1.0, 1.2, 0, 0), au={'mystery': .8, 'tension': .6})
V("The models said a really bad year was extremely unlikely. They were built on how markets had behaved in the past.", 'office', 'dim', fc_=fc(MERTON(960, 1000, 1.0, 'stand', 0, 'det'), 2.2, 2.4), au={'mystery': .8})
V("But in the summer of 1998, markets did something they had not done before. And it started in Moscow.", 'skyline', 'night', (960, 700, 1.0, 1.2, 0, 0), au={'mystery': 1, 'tension': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 3 — THE SUMMER IT BROKE =================
CH(3, 'THE SUMMER IT BROKE')
V("August seventeenth, 1998. Russia's government gives up defending its currency and stops paying its domestic debt.", 'card', card=C(t='headline', paper='THE DAILY LEDGER', date='AUGUST 17, 1998', h='RUSSIA DEFAULTS ON ITS DEBT', sub='Ruble defence abandoned; 90-day freeze on foreign debt payments'), au={'tension': .9, 'hit': .7})
V("Investors around the world panic. They sell anything risky, and rush into the safest bonds they can find.", 'tradefloor', 'red', (960, 520, 1.0, 1.2, 0, 0, 3), TRADERS, fx=['redtick'], au={'tension': 1, 'alarm': .4})
V("Remember those small gaps LTCM bet would close? Now they did the opposite. They got wider. All over the world. At the same time.", 'card', card=C(t='flow', title='WHAT LTCM NEEDED VS WHAT HAPPENED', nodes=['Bet: gaps shrink', 'Russia defaults', 'Panic: everyone wants safety', 'Gaps widen everywhere'], endRed=1, note='Federal Reserve History'), au={'tension': 1, 'pops': 1})
V("The bets were supposed to be spread out. But in a panic, they all moved the same way.", 'office', 'red', fc_=fc(MERI(960, 1000, 1.0, 'stand', 0, 'fear'), 2.2, 2.5), au={'tension': .9, 'hb': .5})
V("On August twenty-first, Federal Reserve History says, the fund suffered huge losses. Every day the gaps grew, the borrowed money made the damage bigger.", 'tradefloor', 'red', (960, 520, 1.0, 1.25, 0, 0, 3), TRADERS, fx=['redtick'], au={'tension': 1, 'tick': .6})
V("The fund lost forty-four percent of its value in August alone.", 'card', card=C(t='bignum', v=44, fmt='raw', suf='%', label='OF THE FUND LOST · AUGUST 1998 ALONE', sub='Federal Reserve History'), au={'tension': 1, 'hit': .9})
V("And with thirty dollars borrowed for every dollar, there was no time to wait for the market to calm down.", 'vault', 'red', (960, 560, 1.0, 1.25, 0, 0, 2), au={'tension': .9, 'tick': .5})
V("Here is the part most people do not know. The partners had put their own fortunes into the fund.", 'boardroom', 'dim', (960, 540, 1.0, 1.15, 0, 0), [MERI(700, 1000, .95, 'sit', 0, 'sad'), SCHOLES(1000, 1000, .95, 'sit', 1, 'sad'), MERTON(1300, 1000, .95, 'sit', 1, 'sad')], au={'sad': .6, 'mystery': .6})
V("According to Harvard Magazine, their stake fell from one point eight billion dollars to twenty-seven million.", 'card', card=C(t='compare', title="THE PARTNERS' OWN MONEY IN LTCM", a=['BEFORE', 1.8e9], b=['AFTER', 2.7e7], cur='$', bcol='#c8392f', note='Harvard Magazine, 2001'), au={'tension': .9, 'hit': .7})
V("Whatever went wrong, they had bet their own money right alongside their investors. And lost almost all of it.", 'office', 'night', fc_=fc(SCHOLES(960, 1000, 1.0, 'stand', 0, 'sad'), 2.2, 2.4), au={'sad': .7})
V("By September, the fund was close to running out of money. And the banks that had lent it billions were starting to get very nervous.", 'bankext', 'dim', (960, 600, 1.0, 1.15, 0, 0), au={'tension': .9, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 4 — ONE ROOM AT THE FED =================
CH(4, 'ONE ROOM AT THE FED')
V("Friday, September eighteenth. LTCM calls the president of the New York Federal Reserve, William McDonough.", 'office', 'dim', fc_=fc(FED(960, 1000, 1.0, 'stand', 0, 'det'), 2.2), hl='WILLIAM McDONOUGH · NEW YORK FED', au={'tension': .8, 'tick': .4})
V("Two days later, a team from the New York Fed goes to the fund's office to look at its books.", 'desk', 'dim', (960, 560, 1.0, 1.2, 0, 0), [FED(700, 1000, 1.0, 'stand', 0, 'det'), MERI(1250, 1000, 1.0, 'sit', 1, 'fear')], au={'tension': .8})
V("What worried the Fed was not one fund. It was what would happen if LTCM had to sell everything at once.", 'wallst', 'red', (960, 600, 1.0, 1.25, 0, 0), au={'tension': .9})
V("Many of Wall Street's biggest banks had lent to LTCM or traded with it. If it failed, they would take losses too.", 'bankext', 'dim', (960, 600, 1.0, 1.2, 0, 0), BANKERS[:3], au={'tension': .8})
V("Its lenders would rush to sell the same bonds, at the same time, into a market already in panic. Prices could crash for everyone.", 'card', card=C(t='flow', title='WHAT THE FED FEARED', nodes=['LTCM fails', 'Lenders sell its bonds', 'Prices crash', 'Losses spread to everyone'], endRed=1, note='Federal Reserve History; CRS'), au={'tension': 1, 'pops': 1})
V("Imagine a pension saver who has never heard of LTCM. In a fire sale like that, even their savings could take a hit.", 'home', 'night', fc_=fc(SAVER(960, 1000, 1.0, 'sit', 0, 'fear'), 2.2, 2.4), au={'tension': .7, 'sad': .4})
V("On the twenty-second of September, the New York Fed invited the heads of the biggest banks on Wall Street. That evening, more than a dozen firms were in the room.", 'boardroom', 'dim', (960, 540, 1.0, 1.2, 0, 0), BANKERS, au={'tension': .9, 'hb': .4})
V("There was one other offer on the table. A group led by Warren Buffett offered two hundred and fifty million dollars to buy out the partners.", 'card', card=F3('A RIVAL OFFER · SEPT 23', [['$250M', 'To buy out the partners'], ['$3.75B', 'New money into the fund'], ['12:30 PM', 'Deadline. Not accepted.']]), au={'tension': .8, 'pops': 1})
V("It was not accepted before its midday deadline. So the bankers kept talking.", 'boardroom', 'night', (960, 540, 1.1, 1.3, 0, 0), BANKERS[1:4], au={'tension': .9, 'tick': .5})
V("At about six in the evening on September twenty-third, they had a deal.", 'card', card=C(t='headline', paper='MARKET WATCH DAILY', date='SEPTEMBER 24, 1998', h='WALL STREET BANKS RESCUE GIANT HEDGE FUND', sub='14 firms put in $3.6 billion for 90% of LTCM'), au={'tension': .9, 'hit': .8})
V("Fourteen banks and brokerage firms put in three point six two five billion dollars. In return, they took ninety percent of the fund.", 'card', card=F3('THE RESCUE', [['14', 'Banks and brokerage firms'], ['$3.625B', 'New capital'], ['90%', 'Of LTCM now theirs']]), au={'tension': .7, 'hit': .6})
V("The Fed did not put in any of its own money. But it was the Fed that brought everyone into the room.", 'bankext', 'day', fc_=fc(FED(960, 1000, 1.0, 'stand', 0, 'det'), 2.2, 2.4), au={'mystery': .6})
V("One firm said no. Bear Stearns refused to chip in. Remember that name. It comes back.", 'wallst', 'dim', (960, 600, 1.1, 1.3, 0, 0), au={'mystery': 1, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 5 — AFTER THE ROOM =================
CH(5, 'AFTER THE ROOM')
V("On October first, Fed chairman Alan Greenspan defended the rescue in Congress.", 'court', 'day', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .6})
V("He said that without it, substantial damage could have been inflicted on many market participants.", 'card', card=C(t='quote', q='Substantial damage could have been inflicted on many market participants.', who='— Alan Greenspan, House testimony, October 1, 1998'), au={'tension': .7, 'hit': .5})
V("In calmer times, he said, LTCM's problems might scarcely have caused a ripple. 1998 was not a calm time.", 'card', card=C(t='quote', q='Might scarcely have caused a ripple in financial markets ... 18 months ago.', who='— Alan Greenspan, October 1, 1998'), au={'tension': .6, 'hit': .4})
V("Critics asked a hard question. If the Fed helps rescue a fund of millionaires, will others take bigger risks next time?", 'tvstudio', 'dim', (960, 560, 1.0, 1.12, 0, 0), au={'mystery': .8})
V("In April 1999, a government working group studied what went wrong. It found that the main limit on LTCM's risk had been its own managers.", 'card', card=C(t='quote', q="The main limitation of LTCM's scale and leverage was that provided by its own managers.", who="— President's Working Group on Financial Markets, 1999 (via CRS)"), au={'mystery': .7, 'hit': .5})
V("In other words, nobody outside the fund had stopped it. The lenders trusted the famous names.", 'wallst', 'dim', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .7})
V("The Fed also cut interest rates three times that autumn, as markets stayed shaky.", 'card', card=C(t='timeline', title='FALL 1998', items=[['AUG 17', 'Russia defaults'], ['SEPT 23', 'LTCM rescue'], ['SEPT 29', 'Rate cut 1'], ['OCT 15', 'Rate cut 2'], ['NOV 17', 'Rate cut 3']], hi=1), au={'tension': .6, 'pops': 1})
V("The banks slowly sold off LTCM's positions. By the end of 1999, they had got their three point six billion back.", 'tradefloor', 'day', (960, 520, 1.0, 1.12, 0, 0), au={'warm': .4})
V("The fund itself was closed in early 2000. Its partners walked away with a tiny fraction of what they had.", 'office', 'dim', (960, 600, 1.0, 1.15, 0, 0), [MERI(960, 1000, 1.0, 'stand', 0, 'sad')], au={'sad': .6})
V("Meriwether started a new fund in 1999. It was hit hard in the next financial crisis, and closed in 2009.", 'skyline', 'night', fc_=fc(MERI(960, 1000, 1.0, 'stand', 0, 'sad'), 2.2), au={'sad': .6, 'mystery': .4})
V("And the two Nobel winners? Today, Scholes is a professor emeritus at Stanford, and Merton is a professor at MIT.", 'office', 'day', (960, 560, 1.0, 1.12, 0, 0), [SCHOLES(760, 1000, 1.0, 'stand', 0, 'soft'), MERTON(1160, 1000, 1.0, 'stand', 1, 'soft')], au={'warm': .4})
V("And Bear Stearns, the bank that refused to help? Ten years later, in March 2008, it was the one that needed rescuing.", 'bankext', 'red', (960, 600, 1.0, 1.25, 0, 0, 2), au={'tension': .9, 'hit': .7})
V("That is the strange thing about risk. It does not care how smart you are. Or who you refused to help.", 'wallst', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .8, 'drop_after': 1}, gap=.9)

# ================= LESSONS / OUTRO =================
V("So what can you take from the geniuses who nearly broke Wall Street?", 'tradefloor', 'night', (960, 520, 1.0, 1.15, 0, 0), au={'mystery': .8})
V("Lesson one. Being smart is not the same as being safe. Even Nobel winners can be wrong about the future.", 'card', card=F3('3 LESSONS FROM LTCM', [['1', 'Smart is not the same as safe']]), au={'warm': .6, 'pops': 1})
V("Lesson two. Borrowing makes small wins bigger, and small losses deadly. Be careful with any debt you use to invest.", 'card', card=F3('3 LESSONS FROM LTCM', [['1', 'Smart is not the same as safe'], ['2', 'Debt turns small losses deadly']]), au={'warm': .6, 'pops': 1})
V("And lesson three. Unlikely does not mean impossible. Keep a cushion for the day the rare thing happens.", 'card', card=F3('3 LESSONS FROM LTCM', [['1', 'Smart is not the same as safe'], ['2', 'Debt turns small losses deadly'], ['3', 'Unlikely is not impossible']]), au={'warm': .6, 'pops': 1})
V("LTCM had the best models money could buy. In 1998, the world simply refused to follow them.", 'skyline', 'night', (960, 700, 1.0, 1.4, 0, 0), au={'mystery': .9, 'sad': .5}, gap=.8)
V("If you want more true stories about money and the people who lose it, subscribe to Dray x finance. And tell me in the comments: would you have invested with the Nobel winners?", 'wallst', 'night', (960, 600, 1.0, 1.1, 0, 0), au={'warm': .6, 'endtail5': 1}, gap=1.2)
CARD(C(t='sources', lines=['Federal Reserve History, "Near Failure of Long-Term Capital Management"', 'Congressional Research Service, RL30232 (1999) and 98-578', 'Harvard Magazine, "Risk without Reward", Jan 2001', 'TIME (2012); NPR (2008); Federal Reserve press releases, 1998', 'Nobel Prize site; Stanford GSB; MIT Sloan; Wikipedia (pointer)']), 4.0, {'warm': .4})
CARD(C(t='blackend'), 1.5, {'silence': 1})
