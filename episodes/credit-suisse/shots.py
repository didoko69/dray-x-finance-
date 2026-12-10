# Dray x finance — "How a 167-Year-Old Bank Died in One Weekend (Credit Suisse)"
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
# Dray x finance — "How a 167-Year-Old Bank Died in One Weekend (Credit Suisse)"   Sources: sources.md
ESC = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='soft', **k: SU(x, y, s, p, f, e, v=1, **k)     # Alfred Escher (1856)
CEO = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=0, **k)      # Credit Suisse management (generic)
SAU = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=3, **k)      # Saudi National Bank chairman
KEL = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=2, **k)      # UBS chairman Colm Kelleher
OFF = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=4, **k)      # officials / regulators (generic)
BNK = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='det', v=0, **k: WK(x, y, s, p, f, e, v=v, **k)  # staff / traders
CLI = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='soft', **k: PX(x, y, s, p, f, e, v=1, **k)     # a typical client (hypothetical)
F = lambda title, rows: C(t='facts', title=title, rows=rows)
FL = lambda title, nodes, **k: C(t='flow', title=title, nodes=nodes, **k)
def one(a, z=1.3, z1=1.48): return dict(cam=(a['x'], 760, z, z1, 0, 0), actors=[a])
def SC(text, env, light, a, au=None, z=1.3, z1=1.48, **kw):
    o = one(a, z, z1); V(text, env, light, o['cam'], o['actors'], au=au, **kw)
def face(a, env='office', light='dim', z=2.2): return CUT(env, light, fc_=fc(a, z))

# ================= COLD OPEN =================
SC("On Sunday, March nineteenth, twenty twenty-three, a bank that had survived a hundred and sixty-seven years was sold off in a single weekend.", 'bankext', 'night', CEO(960, e='fear'), au={'tension': .9, 'hit': 1}, hl='167 YEARS · ONE WEEKEND', z=1.6, z1=1.9,
   cuts=[CUT('card', card=C(t='bignum', v=167, cur='', label='YEARS OLD · SOLD IN ONE WEEKEND', sub='Credit Suisse, founded 1856', fmt='raw'))])
SC("Its rival, U B S, paid three billion Swiss francs. About three point two billion dollars, in shares.", 'boardroom', 'dim', KEL(960, e='det'), au={'tension': .8, 'hit': .6}, z=1.5, z1=1.7,
   cuts=[CUT('card', card=C(t='bignum', v=3e9, cur='CHF ', label='THE PRICE · SUNDAY, MARCH 19', sub='About $3.2 billion, paid in UBS shares'))])
SC("And about sixteen billion francs of its bonds, roughly seventeen billion dollars, were wiped to zero.", 'vault', 'red', BNK(960, e='fear'), au={'tension': 1, 'hit': 1}, fx=['redtick'],
   cuts=[face(BNK(960, e='fear'), 'vault', 'red')])
SC("So why did Credit Suisse collapse? And how does a bank that old die in one weekend?", 'skyline', 'night', CEO(960, e='sad'), au={'mystery': .9}, z=1.2, z1=1.4)
V("What broke the trust? Who said the words that started the final panic? And who paid the bill?", 'card', card=F('3 QUESTIONS', [['1', 'What broke the trust?'], ['2', 'What started the final panic?'], ['3', 'Who paid the bill?']]), au={'mystery': .8, 'pops': 1}, gap=.6)
CARD(C(t='title', a='ONE WEEKEND'), 1.8, {'hit': 1, 'drop': 1})

# ================= CHAPTER 1 — THE RAILWAY BANK =================
CH(1, 'THE RAILWAY BANK')
SC("The story starts in Zurich, in eighteen fifty-six.", 'skyline', 'day', ESC(960, e='soft', s=1.1), au={'warm': .5})
SC("A politician and businessman named Alfred Escher wanted to build railways across Switzerland. Railways needed huge loans.", 'skyline', 'day', ESC(960, p='point', e='soft'), au={'warm': .6}, hl='ALFRED ESCHER · FOUNDER')
SC("So he founded his own bank to raise the money. Its name was the Schweizerische Kreditanstalt. Later, Credit Suisse.", 'bankext', 'day', ESC(960, p='hold', e='soft'), au={'warm': .6})
SC("He also helped found the Swiss Federal Polytechnic, today's E T H Zurich. He was building a country, and his bank paid for it.", 'skyline', 'day', ESC(960, p='point', e='soft'), au={'warm': .5})
SC("His critics called him the Railway Baron. His bank became known as the credit locomotive.", 'skyline', 'dim', ESC(960, e='det'), au={'warm': .5, 'mystery': .3})
V("Over the next century and a half, it grew far beyond trains.", 'card', card=C(t='timeline', title='167 YEARS', items=[['1856', 'Founded for railways'], ['1977', 'Chiasso scandal'], ['1982', 'Seat on the NYSE'], ['1997', 'Credit Suisse Group']], hi=0), au={'warm': .5, 'pops': 1})
SC("There were scandals along the way. In nineteen seventy-seven, the Chiasso affair cost it about one point four billion francs.", 'office', 'dim', CEO(960, e='sad'), au={'mystery': .6, 'hit': .4})
SC("But it survived. In nineteen eighty-two, it became the first Swiss bank with a seat on the New York Stock Exchange.", 'wallst', 'day', CEO(960, p='point', e='soft'), au={'warm': .6})
SC("By the twenty-first century, it was one of Switzerland's two giant banks, with clients and trading floors around the world.", 'tradefloor', 'day', BNK(960, p='point', e='soft'), au={'warm': .6})
SC("Here is the thing to understand about any bank. It does not keep your money in a box. It lends most of it out.", 'vault', 'day', BNK(960, p='hold', e='soft'), au={'mystery': .5})
SC("Think of a coat check at a party. A hundred guests hand in their coats. But only ten coats are on the rack. The rest are lent out.", 'home', 'day', CLI(960, p='hold', e='soft'), au={'warm': .5},
   cuts=[CUT('card', card=FL('HOW A BANK WORKS', ['You deposit money', 'The bank lends most of it', 'Works while people trust it']))])
SC("That works fine, as long as the guests do not all want their coats at once. What keeps them calm is trust.", 'home', 'day', CLI(960, e='soft'), au={'warm': .4, 'mystery': .4})
SC("Then, in March twenty twenty-one, two disasters hit Credit Suisse in the same month.", 'office', 'red', CEO(960, e='fear'), au={'mystery': 1, 'tension': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 2 — TWO DISASTERS =================
CH(2, 'TWO DISASTERS')
SC("The first was a set of investment funds run with a finance company called Greensill.", 'office', 'dim', BNK(960, e='det'), au={'tension': .5}, hl='GREENSILL FUNDS')
SC("The funds lent money to companies against bills that customers had not paid yet. Clients were told it was a careful, low risk product.", 'desk', 'day', CLI(960, p='hold', e='soft'), au={'mystery': .5})
SC("When Greensill ran into trouble, Credit Suisse was forced to freeze about ten billion dollars of these funds.", 'vault', 'red', CLI(960, e='fear'), au={'tension': .8, 'hit': .7},
   cuts=[CUT('card', card=C(t='bignum', v=10000000000, cur='$', label='FUNDS FROZEN · MARCH 2021', sub='Greensill supply chain finance funds'))])
SC("Weeks later came the second blow. A New York investment firm called Archegos collapsed.", 'tradefloor', 'red', BNK(960, e='fear'), au={'tension': .9, 'crowdpanic': .4}, hl='ARCHEGOS')
SC("If you watched our Archegos story, you know how fast it went. Credit Suisse lost five and a half billion dollars.", 'tradefloor', 'red', BNK(960, p='hold', e='fear'), au={'tension': .9, 'hit': .8},
   cuts=[CUT('card', card=C(t='bignum', v=5500000000, cur='$', label='LOST ON ARCHEGOS', sub='Credit Suisse, 2021'))])
SC("Other banks lent to Archegos too. But Credit Suisse lost the most.", 'boardroom', 'dim', CEO(960, e='sad'), au={'mystery': .6})
SC("The bank's own investigation blamed a fundamental failure of management and control at its investment bank.", 'boardroom', 'dim', OFF(960, p='point', e='det'), au={'tension': .6})
V("Its chief executive at the time put it bluntly.", 'card', card=C(t='quote', q='Archegos was discussed, but it was not escalated.', who='— CEO Thomas Gottstein, July 2021'), au={'tension': .6})
SC("Nine people were dismissed. About seventy million dollars in bonuses were cancelled or clawed back.", 'office', 'dim', BNK(960, e='sad'), au={'tension': .5})
SC("Now imagine you are a client, a business owner with your company's savings at Credit Suisse. You read these headlines over breakfast.", 'home', 'day', CLI(960, p='sit', e='soft'), au={'warm': .4, 'mystery': .4},
   cuts=[face(CLI(960, e='fear'), 'home', 'day')])
SC("Would you still feel safe? Over twenty twenty-two, Credit Suisse shares fell about sixty-nine percent.", 'wallst', 'dim', CEO(960, e='sad'), au={'tension': .7},
   cuts=[CUT('card', card=C(t='chart', title='CREDIT SUISSE SHARES IN 2022', pts=[['JAN 2022', 100], ['DEC 2022', 30.7]], color='down', fmt='raw', unit='', labels=True, note='Index: start of 2022 = 100 (-69.3%)'))])
SC("And in October twenty twenty-two, the doubts went online.", 'office', 'red', CLI(960, p='hold', e='fear'), au={'mystery': 1, 'tension': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 3 — THE SLOW RUN =================
CH(3, 'THE SLOW RUN')
SC("In early October, the new chief executive wrote to staff that the bank was at a critical moment. The shares fell by double digits that day.", 'office', 'dim', CEO(960, p='hold', e='det'), au={'tension': .7, 'hit': .5},
   cuts=[CUT('card', card=C(t='quote', q='…a critical moment…', who='— Credit Suisse CEO letter to staff, October 2022'))])
SC("Rumors spread fast on social media. The bank's chairman later called it a social media storm.", 'tvstudio', 'dim', BNK(960, p='hold', e='fear'), au={'tension': .7}, fx=['newsTV'])
SC("And clients started asking for their coats.", 'bankext', 'dim', CLI(960, p='walk', e='fear', mv=120), au={'tension': .8, 'crowdpanic': .4}, fx=['crowdq'], z=1.05, z1=1.2)
SC("Most of it left in about two weeks. In the last three months of the year, clients pulled out more than one hundred and ten billion francs. About a hundred and twenty billion dollars.", 'vault', 'red', BNK(960, e='fear'), au={'tension': .9, 'hit': .8}, fx=['moneyrain'],
   cuts=[CUT('card', card=C(t='bignum', v=110e9, cur='CHF ', label='PULLED OUT · OCT–DEC 2022', sub='More than CHF 110 billion · about $120 billion'))])
V("Over the whole year, the gap was enormous. In twenty twenty-one, clients brought in thirty-one billion francs. In twenty twenty-two, a hundred and twenty-three billion went out.", 'card', card=C(t='compare', title='CLIENT MONEY (BILLION FRANCS)', a=['2021 · IN', 30.9], b=['2022 · OUT', 123.2], fmt='raw', note='Net asset flows, Credit Suisse results'), au={'tension': .8, 'hit': .6})
SC("This was not a one day panic. It was a slow bank run.", 'bankext', 'dim', CLI(960, e='sad'), au={'mystery': .8})
SC("For twenty twenty-two, Credit Suisse reported a loss of seven point three billion francs. Its worst since the financial crisis.", 'boardroom', 'red', CEO(960, e='sad'), au={'tension': .8, 'hit': .6},
   cuts=[CUT('card', card=C(t='bignum', v=7.3e9, cur='CHF ', label='LOST IN 2022', sub='Worst year since the 2008 financial crisis'))])
SC("It raised new money from investors. The biggest new shareholder was the Saudi National Bank, with about nine point nine percent.", 'boardroom', 'day', SAU(960, e='det'), au={'warm': .4, 'mystery': .4})
SC("Then, on Tuesday, March fourteenth, twenty twenty-three, its annual report admitted material weaknesses in its financial controls.", 'desk', 'dim', OFF(960, p='hold', e='det'), au={'tension': .8, 'hit': .5},
   cuts=[CUT('card', card=C(t='headline', paper='MARKET WATCH DAILY', date='MARCH 14, 2023', h='"MATERIAL WEAKNESSES"', sub='Credit Suisse annual report flags control problems'))])
SC("And the timing could not have been worse. Four days earlier, Silicon Valley Bank had collapsed in America.", 'bankext', 'red', CLI(960, e='fear'), au={'tension': .9, 'crowdpanic': .5}, fx=['crowdq'], z=1.05, z1=1.2)
SC("Every investor on earth was now asking one question. Which bank is next?", 'tradefloor', 'red', BNK(960, e='fear'), au={'tension': .9})
SC("The next morning, the answer came from a single interview.", 'tvstudio', 'dim', SAU(960, e='det'), au={'mystery': 1, 'tension': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 4 — FIVE DAYS IN MARCH =================
CH(4, 'FIVE DAYS IN MARCH')
SC("Wednesday, March fifteenth. The chairman of the Saudi National Bank, Ammar Al Khudairy, was asked whether his bank would put in more money.", 'tvstudio', 'day', SAU(960, e='det'), au={'tension': .7}, hl='AMMAR AL KHUDAIRY · SAUDI NATIONAL BANK')
V("His answer.", 'card', card=C(t='quote', q='Absolutely not.', who='— Saudi National Bank chairman, March 15, 2023'), au={'hit': 1, 'tension': .8})
SC("He explained the reason. Owning more than ten percent would bring new regulatory rules. He later said his words were interpreted incorrectly.", 'tvstudio', 'dim', SAU(960, p='point', e='soft'), au={'mystery': .6},
   cuts=[CUT('card', card=C(t='quote', q="We cannot because we would go above 10%. It's a regulatory issue.", who='— Ammar Al Khudairy, March 15, 2023'))])
SC("But markets heard only two words. Credit Suisse shares fell as much as thirty percent, to a record low.", 'tradefloor', 'red', BNK(960, e='fear'), au={'tension': 1, 'crowdpanic': .7, 'hit': 1}, fx=['redtick'],
   cuts=[CUT('card', card=C(t='bignum', v=24, cur='', label='% DOWN IN ONE DAY · MARCH 15', sub='Biggest one-day fall on record', fmt='raw', suf='%'))])
SC("That night, the bank said it would borrow up to fifty billion francs from the Swiss National Bank. About fifty-four billion dollars.", 'vault', 'night', OFF(960, p='hold', e='det'), au={'tension': .8, 'hit': .6})
SC("On Thursday, the shares jumped as much as forty percent. It did not last. Over the week, they lost about a quarter of their value.", 'tradefloor', 'dim', BNK(960, p='point', e='det'), au={'tension': .7}, fx=['greentick'])
SC("Then came the weekend. Swiss officials, regulators and U B S worked through it to find a way out before markets opened on Monday.", 'boardroom', 'night', OFF(960, p='point', e='det'), au={'tension': .9, 'tick': .5},
   cuts=[CUT('boardroom', 'night', (960, 700, 1.1, 1.25, 0, 0), [OFF(700, e='det'), KEL(1220, e='det', f=1)])])
SC("The Swiss president, Alain Berset, said the deal was vital, to stabilize the bank and the global banking system.", 'boardroom', 'night', OFF(960, p='point', e='det'), au={'tension': .7})
SC("A parliamentary inquiry later concluded that without a rescue, Credit Suisse would have been insolvent. It could not have opened on Monday.", 'court', 'dim', OFF(960, e='det'), au={'tension': .8})
SC("On Sunday evening, it was announced. U B S would take over Credit Suisse.", 'bankext', 'night', CEO(960, e='sad'), au={'tension': 1, 'hit': 1},
   cuts=[CUT('card', card=C(t='headline', paper='THE DAILY LEDGER', date='MARCH 19, 2023', h='UBS TAKES OVER CREDIT SUISSE', sub='Emergency deal brokered by the Swiss government'))])
SC("Shareholders got seventy-six Swiss cents per share, paid in U B S stock. They did not even get a vote.", 'boardroom', 'dim', CLI(960, e='sad'), au={'tension': .7},
   cuts=[CUT('card', card=F('THE DEAL', [['CHF 0.76', 'Per Credit Suisse share'], ['CHF 3B', 'Total price (~$3.2B)'], ['NO VOTE', 'Shareholders skipped']]))])
V("Behind it stood the state. A government guarantee of nine billion francs, after U B S took the first five billion of losses. And up to a hundred billion francs of central bank cash.", 'card', card=F('THE SAFETY NET', [['CHF 9B', 'Government loss guarantee'], ['CHF 5B', 'First losses on UBS'], ['CHF 100B', 'Central bank liquidity (~$108B)']]), au={'tension': .8, 'pops': 1})
SC("UBS chairman Colm Kelleher did not pretend it was a normal deal.", 'boardroom', 'night', KEL(960, e='det'), au={'mystery': .5}, hl='COLM KELLEHER · UBS CHAIRMAN',
   cuts=[CUT('card', card=C(t='quote', q="It's a historic day in Switzerland, and a day frankly, we hoped, would not come.", who='— Colm Kelleher, UBS chairman'))])
SC("And here is the twist most people missed.", 'vault', 'dim', BNK(960, e='det'), au={'mystery': 1, 'hit': .6})
SC("Credit Suisse had sold special bonds called A T one. They pay high interest, but they can be wiped out if a bank gets into serious trouble.", 'desk', 'dim', BNK(960, p='point', e='det'), au={'mystery': .6})
SC("Normally, shareholders are first in line to lose. This time, the regulator ordered about sixteen billion francs of these bonds written down to zero. While shareholders still got something.", 'vault', 'red', CLI(960, e='fear'), au={'tension': 1, 'hit': 1},
   cuts=[CUT('card', card=C(t='compare', title='WHO GOT WHAT', a=['SHAREHOLDERS', 3], b=['AT1 BONDHOLDERS', 0], fmt='raw', unit='B francs', note='~CHF 16B of AT1 bonds written to zero (~$17B)'))])
SC("On Monday morning, Credit Suisse shares slumped about sixty percent before trading even began.", 'tradefloor', 'red', BNK(960, e='sad'), au={'tension': .8})
SC("A hundred and sixty-seven years, ended over one weekend. But for the bondholders, the fight was only beginning.", 'skyline', 'night', CEO(960, e='sad'), au={'mystery': 1, 'tension': .6, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 5 — WHO PAID =================
CH(5, 'WHO PAID')
SC("On June twelfth, twenty twenty-three, U B S completed the takeover. The Credit Suisse investment bank would be wound down.", 'bankext', 'day', KEL(960, e='det'), au={'tension': .5})
SC("U B S said it expected to save more than eight billion dollars a year by twenty twenty-seven, by cutting the overlap between the two banks.", 'boardroom', 'day', KEL(960, p='point', e='det'), au={'mystery': .4})
SC("Thousands of jobs were expected to go.", 'office', 'dim', BNK(960, p='hold', e='sad'), au={'sad': .7})
SC("The bondholders went to court. About three thousand of them filed more than three hundred and sixty complaints in Switzerland.", 'court', 'day', CLI(960, p='point', e='det'), au={'tension': .6})
SC("On October first, twenty twenty-five, the Swiss Federal Administrative Court ruled in a lead case that the regulator's write-down order was unlawful.", 'court', 'day', OFF(960, e='det'), au={'tension': .8, 'hit': .8},
   cuts=[CUT('card', card=C(t='headline', paper='THE DAILY LEDGER', date='OCTOBER 2025', h='COURT: AT1 WRITE-DOWN UNLAWFUL', sub='Partial decision · no compensation ordered yet'))])
SC("But it was not the end. The regulator and U B S both appealed to the Federal Supreme Court.", 'court', 'dim', KEL(960, e='det'), au={'mystery': .6})
V("As of late twenty twenty-six, the top court has not published a final ruling. The bonds are still written off.", 'card', card=C(t='timeline', title='THE BOND FIGHT', items=[['MAR 2023', 'AT1 bonds wiped out'], ['OCT 2025', 'Ruled unlawful (lead case)'], ['2025', 'FINMA + UBS appeal'], ['DEC 2026', 'No final ruling yet']], hi=3), au={'mystery': .7, 'pops': 1})
SC("So, back to our three questions. What broke the trust? Years of losses and scandals. Greensill. Archegos. Weak controls.", 'office', 'dim', CEO(960, e='sad'), au={'mystery': .7})
SC("What started the final panic? A bank failure in America, and two words from its biggest shareholder.", 'tvstudio', 'dim', SAU(960, e='det'), au={'mystery': .7})
SC("And who paid the bill? Shareholders, who got cents. Bondholders, who got nothing. And thousands of workers.", 'skyline', 'dim', CLI(960, e='sad'), au={'sad': .7},
   cuts=[CUT('card', card=F('WHO PAID', [['Cents', 'Shareholders: CHF 0.76 a share'], ['Zero', 'AT1 bondholders (~$17B)'], ['Thousands', 'Expected job losses']]))])

# ================= LESSONS / OUTRO =================
V("Lesson one. Trust is a bank's real capital. Once clients start leaving, even a giant can run out of coats.", 'card', card=F('3 LESSONS FROM CREDIT SUISSE', [['1', "Trust is a bank's real capital"]]), au={'warm': .6, 'pops': 1})
V("Lesson two. Big and old does not mean safe. Know how your own deposits are protected, and where the limits are.", 'card', card=F('3 LESSONS FROM CREDIT SUISSE', [['1', "Trust is a bank's real capital"], ['2', 'Big and old does not mean safe']]), au={'warm': .6, 'pops': 1})
V("And lesson three. High interest always has a reason. Read what can happen to your money if things go wrong.", 'card', card=F('3 LESSONS FROM CREDIT SUISSE', [['1', "Trust is a bank's real capital"], ['2', 'Big and old does not mean safe'], ['3', 'High yield = read the fine print']]), au={'warm': .6, 'pops': 1})
SC("Credit Suisse was built to pay for railways. It lasted a hundred and sixty-seven years. Trust left in a few months. The bank was gone in one weekend.", 'skyline', 'night', ESC(960, e='sad'), au={'mystery': .9, 'sad': .5}, gap=.8)
SC("If you enjoyed this story, subscribe to Dray x finance for a new money story every day. And tell me in the comments: would you have pulled your money out in October twenty twenty-two?", 'skyline', 'night', CLI(960, p='lookup', e='soft'), au={'warm': .6, 'endtail5': 1}, z=1.15, z1=1.3, gap=1.2)
CARD(C(t='sources', lines=['UBS media release, March 19, 2023', 'NPR / AP; Reuters via Al Jazeera', 'Fortune / Bloomberg; CNBC; Swissinfo', 'DLA Piper; finews; Oxford Business Law Blog', 'Swiss FDFA (Alfred Escher)']), 4.0, {'warm': .4})
CARD(C(t='blackend'), 1.5, {'silence': 1})

# ---------- extra camera angles in the first 100 s ----------
def ADD(start, *cuts):
    d = next(s for s in S if (s.get('text') or '').startswith(start)); d['cuts'] = d.get('cuts', []) + list(cuts)
ADD('The story starts', CUT('skyline', 'dim', (960, 760, 1.15, 1.35, 0, 0), [ESC(960, e='soft')]))
ADD('A politician', face(ESC(960, e='soft'), 'skyline', 'day'))
ADD('So he founded', CUT('bankext', 'day', (960, 760, 1.4, 1.6, 0, 0), [ESC(960, e='soft')]))
ADD('His critics', face(ESC(960, e='det'), 'skyline', 'dim'))
ADD('There were scandals', face(CEO(960, e='sad'), 'office', 'dim'))
ADD('But it survived', CUT('skyline', 'day', (960, 760, 1.2, 1.4, 0, 0), [CEO(960, e='soft')]))
