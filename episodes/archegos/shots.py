# Dray x finance — "He Lost $20 Billion in 2 Days — The Archegos Story"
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
HWANG = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=1, **k)   # grey hair
BANKER = lambda x, y=1000, s=1, p='stand', f=0, e='fear', v=0, **k: SU(x, y, s, p, f, e, v=v, **k)
JUDGE = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=2, **k)
TRADERS = [BANKER(500 + i * 220, 1000, .85, 'stand', i % 2, 'fear', v=i % 5) for i in range(5)]

# ================= COLD OPEN =================
V("In two days in March 2021, one investor lost twenty billion dollars. Almost nobody had ever heard his name.", 'card', card=C(t='bignum', v=2e10, cur='$', label='WEALTH LOST IN TWO DAYS · BLOOMBERG ESTIMATE', sub='One investor. Almost nobody knew his name.'), au={'tension': .8, 'hit': .8}, gap=.1)
V("How does one man lose twenty billion dollars in two days? And how does he drag some of the biggest banks in the world down with him?", 'tradefloor', 'red', (960, 520, 1.0, 1.2, 0, 0, 3), TRADERS, fx=['redtick'], au={'tension': .9, 'alarm': .4})
V("His name is Bill Hwang. And most of the money he was betting was never his. It was borrowed.", 'skyline', 'night', fc_=fc(HWANG(960, 1000, 1.0, 'stand', 0, 'det'), 2.2, 2.5), hl='BILL HWANG · ARCHEGOS', au={'mystery': .9, 'tension': .6})
V("Three questions. Who was he? How did the banks not see it coming? And who paid?", 'card', card=C(t='facts', title='3 QUESTIONS', rows=[['1', 'Who was Bill Hwang?'], ['2', 'Why did no bank see it coming?'], ['3', 'Who paid for it?']]), au={'tension': .7, 'pops': 1})
V("The banks lost around ten billion dollars. And in the end, a jury convicted Hwang of fraud and market manipulation.", 'card', card=C(t='bignum', v=1e10, cur='$', label='BANK LOSSES · ABOUT', sub='Reported by Reuters and Bloomberg'), au={'tension': .8, 'hit': .7})
V("Hwang denied the charges. His conviction is under appeal. This is the story of Archegos.", 'court', 'dim', fc_=fc(HWANG(960, 1000, 1.0, 'stand', 0, 'sad'), 2.2), au={'mystery': .8, 'tension': .5, 'drop_after': 1}, gap=.7)
CARD(C(t='title', a='ARCHEGOS'), 2.0, {'hit': 1, 'drop': 1})

# ================= CHAPTER 1 — THE FIRE SALE =================
CH(1, 'THE FIRE SALE')
V("Friday, the twenty-sixth of March, 2021. Wall Street opens as normal.", 'wallst', 'day', (960, 650, 1.0, 1.15, 0, -40), au={'cityamb': .5, 'mystery': .4})
V("But inside several of the world's biggest banks, phones are ringing, and nobody is calling to say hello.", 'bankext', 'dim', (960, 560, 1.1, 1.25, 0, 0), au={'tension': .8, 'tick': .5})
V("A client of theirs has just defaulted on margin calls. A margin call is a demand to put up more money, right now.", 'card', card=C(t='flow', title='WHAT IS A MARGIN CALL?', nodes=['You borrow to invest', 'The price falls', 'Bank demands more cash', "You can't pay"], endRed=1), au={'tension': .7, 'pops': 1})
V("Think of a mortgage. Your house loses value, and the bank says: top up your deposit by tomorrow, or we sell.", 'home', 'day', (960, 560, 1.0, 1.15, 0, 0), au={'warm': .3, 'tension': .5})
V("The client could not pay. So the banks did the only thing left. They sold everything he owned, as fast as they could.", 'tradefloor', 'red', (960, 520, 1.0, 1.2, 0, 0, 3), TRADERS, fx=['redtick'], au={'tension': 1, 'alarm': .5})
V("Goldman Sachs was reportedly first, with a block of shares worth between three and four billion dollars. Over the day, it sold more than ten billion.", 'card', card=C(t='facts', title='MARCH 26, 2021 · BLOCK SALES (REPORTED)', rows=[['$10B+', 'Goldman Sachs, over the day'], ['$8B', 'Morgan Stanley'], ['$4B', 'Deutsche Bank']]), au={'tension': .9, 'hit': .6})
V("The stocks being dumped included ViacomCBS. In one day, its shares fell twenty-seven percent.", 'card', card=C(t='chart', title='VIACOMCBS SHARES, MARCH 26 (BEFORE = 100)', pts=[['BEFORE', 100], ['AFTER', 73]], color='down', fmt='raw', unit='', labels=True, note='−27% in one day'), au={'tension': 1, 'hit': .8})
V("In less than a week, more than one hundred billion dollars of stock market value was wiped out.", 'card', card=C(t='bignum', v=1e11, cur='$', label='STOCK VALUE WIPED OUT · UNDER A WEEK', sub='Reuters'), au={'tension': 1, 'hit': .8})
V("On Monday, the fallout reached the banks themselves. Credit Suisse shares fell fourteen percent. Nomura fell sixteen.", 'card', card=C(t='compare', title='BANK SHARES, MONDAY MARCH 29', a=['CREDIT SUISSE FELL', 14], b=['NOMURA FELL', 16], fmt='raw', unit='%', note='Both warned of significant losses'), au={'tension': .9, 'hit': .6})
V("Their warning was brief. A client had failed to meet its commitments. But who was the client?", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': 1, 'tension': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 2 — THE MAN NOBODY KNEW =================
CH(2, 'THE MAN NOBODY KNEW')
V("The answer was a fund almost nobody had heard of. Archegos Capital Management, run by Bill Hwang from New York.", 'office', 'day', fc_=fc(HWANG(960, 1000, 1.0, 'stand', 0, 'soft'), 2.2), au={'mystery': .8, 'warm': .3})
V("Archegos is Greek for leader. Hwang founded it in 2013, as a family office, a firm that manages one family's own money.", 'card', card=C(t='facts', title='ARCHEGOS CAPITAL MANAGEMENT', rows=[['2013', 'Founded by Bill Hwang'], ['New York', 'Family office'], ['Greek', 'For "leader"']]), au={'mystery': .6, 'pops': 1})
V("That mattered. A family office does not manage outside investors' money, so it faces far fewer rules. And far less disclosure.", 'boardroom', 'day', (960, 520, 1.0, 1.15, 0, 0), [HWANG(500, 1000, .95, 'sit', 0, 'soft'), SU(1420, 1000, .95, 'sit', 1, 'det', v=2)], au={'mystery': .7, 'tension': .4})
V("Hwang was not new to markets. He had earlier run a hedge fund called Tiger Asia, part of the so-called Tiger Cub family of funds.", 'wallst', 'day', (960, 600, 1.1, 1.0, 0, 0), au={'warm': .4, 'mystery': .4})
V("In 2012, Tiger Asia pleaded guilty to insider trading in Chinese bank stocks, and paid a forty-four million dollar fine.", 'card', card=C(t='headline', paper='MARKET WATCH DAILY', date='2012', h='TIGER ASIA PLEADS GUILTY TO INSIDER TRADING', sub='Fined $44 million over Chinese bank stocks'), au={'tension': .6, 'hit': .5})
V("In 2014, Hwang was banned from trading in Hong Kong for four years.", 'court', 'dim', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .6, 'mystery': .5})
V("Most people would have expected that to be the end of the story. Instead, it was the beginning of Archegos.", 'skyline', 'night', (960, 800, 1.3, 1.5, 0, 0), [HWANG(960, 1080, 1.4, 'stand', 1, 'soft')], au={'mystery': 1, 'tension': .6})
V("By 2020, Archegos was reported to manage around ten billion dollars. At one point, more than thirty-six billion.", 'card', card=C(t='chart', title='ARCHEGOS ASSETS (REPORTED)', pts=[['2020', 1e10], ['PEAK', 3.6e10]], color='up', cur='$', note='Reported figures; Reuters, finews'), au={'warm': .5, 'pops': .6})
V("And with borrowed money, he had built exposure to stocks of around one hundred and sixty billion dollars.", 'card', card=C(t='bignum', v=1.6e11, cur='$', label='STOCK EXPOSURE · BUILT WITH BORROWED MONEY', sub='Reuters'), au={'tension': .8, 'hit': .8, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 3 — THE INVISIBLE BET =================
CH(3, 'THE INVISIBLE BET')
V("How does a fund that size stay hidden? The answer is a tool called a total return swap.", 'desk', 'dim', (700, 540, 1.1, 1.3, 0, 0), au={'mystery': .8, 'tension': .5})
V("Imagine you want to bet on a stock, but you do not want anyone to see your name on it.", 'office', 'day', (960, 600, 1.0, 1.15, 0, 0), [HWANG(960, 1000, 1.0, 'point', 0, 'det')], au={'mystery': .6})
V("So you ask a bank to buy the shares for you. The bank owns them. You simply take the profit, or the loss.", 'card', card=C(t='flow', title='A TOTAL RETURN SWAP', nodes=['Archegos picks a stock', 'Bank buys the shares', 'Bank shows as the owner', 'Archegos takes gain or loss'], note='Archegos stayed off the shareholder lists'), au={'mystery': .7, 'pops': 1})
V("The result: Archegos did not have to disclose its giant positions, the way owning the shares directly would have required.", 'card', card=C(t='facts', title='WHY IT WAS INVISIBLE', rows=[['Bank', 'Appears as owner of the shares'], ['Archegos', 'Not shown as owner'], ['Public', "Can't see the size"]]), au={'mystery': .7, 'pops': 1})
V("And Archegos used several banks at once. Each bank saw only its own slice. None of them could see the whole.", 'card', card=C(t='flow', title='EACH BANK SAW ONE SLICE', nodes=['Bank A sees a slice', 'Bank B sees a slice', 'Bank C sees a slice', 'Nobody sees the total'], endRed=1), au={'tension': .8, 'pops': 1})
V("Think of ten people each lending the same neighbor a ladder, and nobody knowing he borrowed ten. That is what the banks were doing with money.", 'home', 'day', (960, 560, 1.0, 1.15, 0, 0), au={'mystery': .6, 'tension': .4})
V("Then there was leverage. Nomura, according to reports, gave Archegos about four times the leverage of a typical hedge fund.", 'card', card=C(t='compare', title='LEVERAGE (REPORTED)', a=['TYPICAL FUND', 1], b=['ARCHEGOS AT NOMURA', 4], fmt='raw', unit='×', note='The TRADE, July 2021'), au={'tension': .8, 'hit': .6})
V("Leverage works like a magnifying glass. A small rise becomes a big win. And a small fall becomes a disaster.", 'tradefloor', 'day', (960, 520, 1.0, 1.12, 0, 0), fx=['greentick'], au={'warm': .4, 'tension': .5})
V("Prosecutors later said that Hwang did not only borrow. They said he also lied to the banks.", 'court', 'dim', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .8, 'mystery': .6})
V("According to the Justice Department, Archegos gave banks false and misleading statements about its portfolio, to keep them lending.", 'card', card=C(t='quote', q='False and misleading statements to Archegos\'s counterparties.', who='— US Department of Justice (charged, then found by a jury)'), au={'tension': .8, 'hit': .6})
V("And, prosecutors said, it manipulated stock prices by trading in ways meant to push them up, including near the close of the day.", 'tradefloor', 'dim', (960, 500, 1.0, 1.2, 0, 0), fx=['greentick'], au={'tension': .8})
V("Prosecutors said the goal was simple: keep the banks trading with Archegos, and keep them lending.", 'card', card=C(t='flow', title='WHY IT MATTERED (SIMPLIFIED)', nodes=['Prices pushed up', 'Portfolio looks strong', 'Banks keep trading', 'Banks keep lending'], note='Simplified illustration of the allegations; jury convicted in July 2024'), au={'tension': .9, 'pops': 1, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 4 — THREE DAYS IN MARCH =================
CH(4, 'THREE DAYS IN MARCH')
V("By March 2021, Archegos had put huge amounts into a small group of stocks, including ViacomCBS and Discovery.", 'card', card=C(t='facts', title='MARCH 2021 · HEAVILY CONCENTRATED', rows=[['ViacomCBS', 'Giant position'], ['Discovery', 'Giant position'], ['Few stocks', 'Huge borrowed bets']]), au={'tension': .7, 'pops': 1})
V("On Monday the twenty-second, ViacomCBS announced it would sell new shares to raise money.", 'card', card=C(t='headline', paper='THE DAILY LEDGER', date='MARCH 22, 2021', h='VIACOMCBS ANNOUNCES NEW SHARE SALE', sub='Stock offering announced'), au={'tension': .7, 'hit': .6})
V("A share sale usually pushes a price down. And Hwang's bets only worked if prices kept rising.", 'office', 'dim', fc_=fc(HWANG(960, 1000, 1.0, 'stand', 0, 'fear'), 2.4, 2.7), au={'tension': .9})
V("The next day, according to the Justice Department, Hwang directed nearly a billion dollars in additional purchases.", 'tradefloor', 'dim', (960, 520, 1.0, 1.15, 0, 0), fx=['greentick'], au={'tension': .9, 'tick': .6})
V("He was doubling down.", 'card', card=C(t='bignum', v=1e9, cur='$', label='NEARLY $1 BILLION OF EXTRA BUYING · MARCH 23', sub='US Department of Justice'), au={'tension': .9, 'hit': .7})
V("It did not work. When markets closed on Wednesday, the twenty-fourth, Archegos faced margin calls it could not meet.", 'card', card=C(t='timeline', title='THE THREE DAYS', items=[['MAR 22', 'ViacomCBS share sale announced'], ['MAR 23', 'Hwang buys nearly $1B more'], ['MAR 24', 'Margin calls Archegos cannot meet'], ['MAR 26', 'Banks dump the shares']], hi=2), au={'tension': 1, 'hit': .8})
V("What happened next was a race between the banks. And the order in which they sold would decide who lost.", 'tradefloor', 'red', (960, 520, 1.0, 1.2, 0, 0, 3), TRADERS, au={'tension': 1, 'alarm': .4})
V("By Friday morning, there was no more time. The selling began.", 'boardroom', 'dim', (960, 520, 1.0, 1.12, 0, 0), [BANKER(500, 1000, .95, 'sit', 0, 'fear', v=1), BANKER(1420, 1000, .95, 'sit', 1, 'fear', v=3)], au={'tension': .9})
V("Goldman and Morgan Stanley sold fast, and limited their losses. Deutsche Bank sold quickly too. The banks that moved slower were left holding the pain.", 'card', card=C(t='compare', title='WHO MOVED FIRST?', a=['FAST SELLERS', 'LIMITED LOSSES'], b=['SLOWER BANKS', 'BIG LOSSES'], fmt='raw', note='Goldman, Morgan Stanley, Deutsche vs Credit Suisse, Nomura'), au={'tension': .9, 'hit': .5})
V("As for Hwang, Bloomberg estimated that he lost twenty billion dollars in two days. The Wall Street Journal's estimate was lower: eight billion over ten days.", 'card', card=C(t='compare', title="HWANG'S PERSONAL LOSS (ESTIMATES)", a=['BLOOMBERG · 2 DAYS', 20], b=['WSJ · 10 DAYS', 8], fmt='raw', unit='B', note='Different methods, same disaster'), au={'tension': .9, 'hit': .8})
V("Either way, one of the largest personal wealth losses in modern financial history. Gone in a matter of days.", 'office', 'night', fc_=fc(HWANG(960, 1000, 1.0, 'stand', 0, 'sad'), 2.3, 2.6), au={'sad': .7, 'tension': .6, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 5 — WHO PAID =================
CH(5, 'WHO PAID')
V("In the first days of April, the banks began to count. And the numbers kept growing.", 'bankext', 'dim', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .7, 'mystery': .5})
V("Credit Suisse first reported a loss of four point seven billion dollars. Later, it raised that to five and a half billion.", 'card', card=C(t='bignum', v=5.5e9, cur='$', label='CREDIT SUISSE · ARCHEGOS LOSS', sub='First reported as $4.7 billion'), au={'tension': .9, 'hit': .8})
V("Nomura lost about two point eight five billion. Morgan Stanley, around nine hundred and eleven million.", 'card', card=C(t='chart', title='BANK LOSSES FROM ARCHEGOS', pts=[['CREDIT SUISSE', 5.5e9], ['NOMURA', 2.85e9], ['MORGAN STANLEY', 9.11e8]], color='down', cur='$', note='Other banks also reported losses.'), au={'tension': .9, 'hit': .5})
V("In total, the banks lost roughly ten billion dollars. Money that had been lent, in part, on statements prosecutors said were false.", 'card', card=C(t='bignum', v=1e10, cur='$', label='TOTAL BANK LOSSES · ROUGHLY', sub='Reuters, Bloomberg'), au={'tension': .8, 'hit': .7})
V("At Credit Suisse, the damage was bigger than money. Its chief risk and compliance officer and the head of its investment bank both lost their jobs.", 'office', 'dim', (960, 600, 1.0, 1.15, 0, 0), [BANKER(960, 1000, 1.0, 'stand', 0, 'sad', v=1)], au={'sad': .6, 'tension': .6})
V("In 2023, regulators in the US and the UK fined Credit Suisse three hundred and eighty-seven million dollars over its Archegos failures.", 'card', card=C(t='bignum', v=3.87e8, cur='$', label='CREDIT SUISSE FINE · JULY 2023', sub='US and UK regulators'), au={'tension': .7, 'hit': .5})
V("By then the bank was in far deeper trouble. In 2023, it was taken over by UBS in an emergency deal. Archegos was one of its many problems.", 'bankext', 'dim', (960, 560, 1.2, 1.0, 0, 0), au={'mystery': .6, 'sad': .5})
V("And then there were the people who never made any of these decisions. Archegos employees, whose pay was partly deferred, lost millions.", 'office', 'dim', (960, 600, 1.0, 1.15, 0, 0), [WK(700, 1000, .95, 'stand', 0, 'sad', v=1), WK(1220, 1000, .95, 'stand', 1, 'sad', v=2)], au={'sad': .8, 'tension': .4})
V("Imagine working there for years. Your bonus is waiting in an account. And then, one day, it is simply gone.", 'home', 'night', (960, 560, 1.0, 1.15, 0, 0), au={'sad': .8, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 6 — THE RECKONING =================
CH(6, 'THE RECKONING')
V("On the twenty-seventh of April, 2022, Hwang and his former chief financial officer, Patrick Halligan, were arrested.", 'court', 'day', (960, 560, 1.0, 1.15, 0, 0), [HWANG(700, 1000, .95, 'stand', 0, 'sad'), SU(1220, 1000, .95, 'stand', 1, 'sad', v=3)], hl='HWANG · HALLIGAN', au={'tension': .8})
V("Prosecutors in Manhattan charged them with racketeering conspiracy, securities fraud and wire fraud. Both denied the charges.", 'card', card=C(t='facts', title='THE CHARGES (APRIL 2022)', rows=[['Racketeering', 'Conspiracy'], ['Securities fraud', 'Market manipulation'], ['Wire fraud', 'Both men denied it']]), au={'tension': .8, 'pops': 1})
V("In July 2024, after a nine-week trial, a jury found Hwang guilty on charges including racketeering conspiracy, securities fraud and market manipulation.", 'court', 'day', fc_=fc(HWANG(960, 1000, 1.0, 'stand', 0, 'fear'), 2.2, 2.5), au={'tension': .9, 'hit': .6})
V("Halligan was convicted too. In November 2024, the judge, Alvin Hellerstein, sentenced Hwang to eighteen years in prison.", 'card', card=C(t='bignum', v=18, cur='', label="BILL HWANG'S SENTENCE · NOVEMBER 2024", sub='Years in prison', fmt='raw', suf=' YEARS'), au={'tension': 1, 'hit': 1})
V("Prosecutors had asked for twenty-one years. The judge said that the losses were larger than any other he had dealt with.", 'court', 'dim', fc_=fc(JUDGE(960, 1000, 1.0, 'stand', 0, 'det'), 2.2), hl='JUDGE ALVIN HELLERSTEIN', au={'tension': .9})
V("A prosecutor called it \"a national calamity.\" Hwang's own lawyers said his net worth was now, at most, fifty-five million dollars.", 'card', card=C(t='quote', q='A rare class of cases that truly could be described as a national calamity.', who='— Prosecutor Andrew Thomas, Nov 2024'), au={'tension': .8, 'hit': .5})
V("The Justice Department also said Hwang was ordered to pay more than nine billion dollars in restitution.", 'card', card=C(t='bignum', v=9e9, cur='$', label='RESTITUTION ORDERED · MORE THAN', sub='US Department of Justice'), au={'tension': .7, 'hit': .6})
V("So where do things stand at the end of November 2026? In the latest reports we found, Hwang is not in prison. He is free on bail while he appeals.", 'court', 'day', fc_=fc(HWANG(960, 1000, 1.0, 'stand', 0, 'det'), 2.2), au={'tension': .6, 'mystery': .5})
V("His appeal, together with Halligan's, was consolidated at the Second Circuit in May 2026. We found no ruling as of today.", 'card', card=C(t='timeline', title='WHERE THINGS STAND', items=[['JUL 2024', 'Jury convicts Hwang'], ['NOV 2024', '18-year sentence'], ['2025', 'Pardon application filed'], ['MAY 2026', 'Appeals consolidated'], ['NOW', 'Free on bail, no ruling']], hi=4), au={'tension': .7})
V("A Justice Department website notice lists a pardon application from Hwang, submitted in 2025. The White House declined to comment, and no decision has been reported.", 'prison', 'dim', (960, 560, 1.0, 1.12, 0, 0), au={'sad': .6, 'tension': .5})

# ================= LESSONS / OUTRO =================
V("So what can an ordinary investor take from a hedge fund that lost twenty billion dollars in two days?", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .8})
V("Lesson one. Borrowed money magnifies everything. A small drop does not take your profit. It takes your whole position.", 'card', card=C(t='facts', title='3 LESSONS FROM ARCHEGOS', rows=[['1', 'Borrowed money magnifies losses']]), au={'warm': .6, 'pops': 1})
V("Lesson two. Concentration is a bet, not a strategy. The more of your money sits in one idea, the more that one idea decides your fate.", 'card', card=C(t='facts', title='3 LESSONS FROM ARCHEGOS', rows=[['1', 'Borrowed money magnifies losses'], ['2', 'Concentration is a bet, not a strategy']]), au={'warm': .6, 'pops': 1})
V("And lesson three. If nobody can see the whole picture, the risk is bigger than anyone thinks. Always ask what you cannot see.", 'card', card=C(t='facts', title='3 LESSONS FROM ARCHEGOS', rows=[['1', 'Borrowed money magnifies losses'], ['2', 'Concentration is a bet, not a strategy'], ['3', 'Hidden risk is still risk']]), au={'warm': .6, 'pops': 1})
V("Bill Hwang lost twenty billion dollars in two days. The banks lost about ten billion. And the one thing nobody saw in time was the size of the bet.", 'vault', 'dim', (300, 460, 1.0, 1.5, 0, 0), au={'mystery': .9, 'sad': .5}, gap=.8)
V("If you enjoyed this story, subscribe to Dray x finance for more stories about money, power and the people who lose it. And tell me in the comments: should the banks share the blame?", 'skyline', 'night', (960, 700, 1.0, 1.1, 0, 0), au={'warm': .6, 'endtail5': 1}, gap=1.2)
CARD(C(t='sources', lines=['US Department of Justice (SDNY), sentencing release, Dec 2024', 'Reuters via Al Jazeera and NBC News, Nov 2024', 'The TRADE: The collapse of Archegos, July 2021', 'Bloomberg, Apr 2021 and Jan 2026 reporting', 'Wikipedia (pointer to WSJ, FT, Reuters)']), 4.0, {'warm': .4})
CARD(C(t='blackend'), 1.5, {'silence': 1})
