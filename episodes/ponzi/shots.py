# Dray x finance — "The Man Who Gave Ponzi Schemes Their Name"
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
PON = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='soft', **k: SU(x, y, s, p, f, e, v=0, **k)     # Charles Ponzi
BAR = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=1, **k)      # Clarence Barron
PRIDE = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=3, **k)    # auditor Edwin Pride
MCM = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='det', **k: WK(x, y, s, p, f, e, v=2, **k)      # William McMasters
REP = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='det', v=0, **k: WK(x, y, s, p, f, e, v=v, **k)  # reporters
SAVER = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='soft', **k: PX(x, y, s, p, f, e, v=1, **k)
F = lambda title, rows: C(t='facts', title=title, rows=rows)
FL = lambda title, nodes, **k: C(t='flow', title=title, nodes=nodes, **k)
def one(a, z=1.3, z1=1.48): return dict(cam=(a['x'], 760, z, z1, 0, 0), actors=[a])
def SC(text, env, light, a, au=None, z=1.3, z1=1.48, **kw):
    o = one(a, z, z1); V(text, env, light, o['cam'], o['actors'], au=au, **kw)
def face(a, env='office', light='dim', z=2.2): return CUT(env, light, fc_=fc(a, z))
def two(env, light, acts, z=1.1, z1=1.25, y=700): return CUT(env, light, (960, y, z, z1, 0, 0), acts)

# ================= COLD OPEN =================
SC("In nineteen twenty, one man in Boston took in an estimated fifteen million dollars. By paying old investors with new investors' money.", 'bankext', 'day', PON(960, p='hold', e='soft'), au={'tension': .9, 'hit': 1}, hl='$15 MILLION IN 8 MONTHS', z=1.75, z1=2.0, fx=['moneyrain'],
   cuts=[CUT('card', card=F('BOSTON · 1920', [['$15M', 'Taken in (estimate)'], ['50%', 'Promised in 45 days']]))])
SC("People lined up four abreast outside his office, cash in hand.", 'bankext', 'day', SAVER(960, p='hold'), au={'tension': .7, 'crowdpanic': .4}, fx=['crowdq'], z=1.05, z1=1.2,
   cuts=[face(SAVER(960, e='soft'), 'bankext', 'day')])
SC("His name was Charles Ponzi. And his name became the word for the trick.", 'office', 'dim', PON(960, e='det'), au={'tension': .8, 'mystery': .8, 'hit': .5}, hl='CHARLES PONZI', z=1.7, z1=1.95)
SC("So who was Charles Ponzi, and how does a Ponzi scheme really work?", 'office', 'dim', PON(960, e='soft'), au={'mystery': .9},
   cuts=[CUT('desk', 'dim', (700, 560, 1.2, 1.4, 0, 0))])
V("Where did the profit really come from? Who saw through it? And what happened to the money?", 'card', card=F('3 QUESTIONS', [['1', 'Where did the profit come from?'], ['2', 'Who saw through it?'], ['3', 'Where did the money go?']]), au={'mystery': .8, 'pops': 1}, gap=.6)
CARD(C(t='title', a='THE ORIGINAL'), 1.8, {'hit': 1, 'drop': 1})

# ================= CHAPTER 1 — TWO DOLLARS AND FIFTY CENTS =================
CH(1, '$2.50 AND A DREAM')
SC("Charles Ponzi was born in Italy in eighteen eighty-two.", 'skyline', 'day', PON(960, e='soft', s=1.1), au={'warm': .5})
SC("On the fifteenth of November, nineteen oh three, he stepped off a ship in Boston Harbor.", 'skyline', 'dim', PON(960, p='walk', e='soft', mv=140), au={'warm': .5, 'mystery': .3})
SC("He later said he landed with two dollars and fifty cents in cash, and one million dollars in hopes.", 'skyline', 'day', PON(960, p='hold', e='soft'), au={'warm': .6},
   cuts=[CUT('card', card=C(t='quote', q='I landed in this country with $2.50 in cash and $1 million in hopes.', who='— Charles Ponzi'))])
SC("The hopes took a long time to pay. He waited tables in New York. He painted signs in Florida.", 'office', 'day', PON(960, p='hold', e='sad'), au={'warm': .4})
SC("Then he went to Montreal, and worked as a clerk at a bank.", 'bankext', 'day', PON(960, p='stand', e='soft'), au={'mystery': .5})
SC("There, he was convicted of forging checks. He spent time in a Canadian prison, from about nineteen oh eight to nineteen ten.", 'prison', 'dim', PON(960, p='sit', e='sad'), au={'tension': .6, 'hit': .5})
SC("Soon after, he was jailed again, in Atlanta. This time for smuggling five Italians into the United States from Canada.", 'prison', 'dim', PON(960, e='sad'), au={'tension': .6})
V("Two prisons. Two countries. Remember that. In nineteen twenty, it would matter a great deal.", 'card', card=C(t='timeline', title='BEFORE BOSTON', items=[['1903', 'Arrives with $2.50'], ['1908', 'Forgery · Canada'], ['1910', 'Smuggling · Atlanta'], ['1917', 'Back in Boston']], hi=1), au={'mystery': .8, 'pops': 1})
SC("By nineteen seventeen, he was back in Boston, working as a clerk. The next year, he married Rose Gnecco.", 'office', 'day', PON(960, e='soft'), au={'warm': .6})
SC("He took over her father's grocery business. He ran it badly.", 'home', 'dim', PON(960, e='sad'), au={'warm': .3, 'mystery': .4})
SC("He was in his late thirties, and still looking for the big idea. In the summer of nineteen nineteen, it arrived in the mail.", 'desk', 'dim', PON(1500, p='hold', e='soft'), au={'mystery': 1, 'tension': .5, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 2 — THE COUPON =================
CH(2, 'THE COUPON')
SC("A letter came from Spain. Inside was a small piece of paper. An international reply coupon.", 'desk', 'dim', PON(1500, p='hold', e='det'), au={'mystery': .8}, hl='THE REPLY COUPON')
V("These coupons were created in nineteen oh six, so a person could pay for someone in another country to write back.", 'card', card=FL('HOW A REPLY COUPON WORKS', ['Buy a coupon', 'Mail it abroad', 'Swap it for a stamp']), au={'warm': .4, 'pops': 1})
V("The coupon from Spain had cost thirty centavos. In America, it could be swapped for a five cent stamp. The exchange rate was fixed by an international treaty.", 'card', card=F('ONE COUPON', [['30 centavos', 'Price in Spain'], ['5¢ stamp', 'What it buys in the US']]), au={'mystery': .6, 'pops': 1})
SC("But the Spanish peseta had fallen against the dollar. So on paper, buying coupons in Spain and cashing them in America gave a profit of about ten percent.", 'desk', 'day', PON(960, p='point', e='soft'), au={'warm': .5, 'mystery': .4})
SC("Think of a store gift card you can buy cheaply abroad and spend at full price at home. Small gap. Do it a million times, and maybe you are rich.", 'home', 'day', SAVER(960, p='hold', e='soft'), au={'warm': .5})
SC("There was one catch. The coupons turned into stamps, not cash. And postal officials later said that speculating in them was impossible under the rules.", 'office', 'dim', PON(960, e='det'), au={'mystery': .8, 'tension': .5},
   cuts=[face(PON(960, e='det'), 'office', 'dim')])
SC("Ponzi set up a business anyway. He called it the Securities Exchange Company.", 'office', 'day', PON(960, p='point', e='soft'), au={'warm': .5, 'hit': .4}, hl='SECURITIES EXCHANGE COMPANY')
V("His first offer was fifty percent profit in ninety days. Then he made it faster. Fifty percent in forty-five days.", 'card', card=C(t='compare', title='THE PROMISE', a=['FIRST OFFER', 90], b=['THEN', 45], fmt='raw', unit=' days', note='Same 50% profit, half the time'), au={'tension': .7, 'hit': .7})
SC("To put that in perspective. A hundred dollars in, a hundred and fifty out, in about six weeks.", 'home', 'day', SAVER(960, p='hold', e='soft'), au={'warm': .5},
   cuts=[CUT('card', card=FL('$100 WITH PONZI', ['Give $100', 'Wait 45 days', 'Get $150']))])
SC("Agents who brought in new money earned a ten percent commission. And early investors really were paid.", 'wallst', 'day', REP(960, p='point', e='soft', v=1), au={'warm': .6})
SC("That was the secret. Not the coupons. The payments themselves. Every happy investor told a neighbor.", 'bankext', 'day', SAVER(960, p='point', e='soft'), au={'warm': .5, 'mystery': .5}, fx=['crowdq'], z=1.05, z1=1.2)
SC("By mid July nineteen twenty, according to the A B A Journal, he was collecting as much as two hundred and fifty thousand dollars a day.", 'vault', 'day', PON(960, p='hold', e='soft'), au={'tension': .6, 'warm': .4}, fx=['moneyrain'],
   cuts=[CUT('card', card=C(t='bignum', v=250000, cur='$', label='TAKEN IN PER DAY · MID-JULY 1920', sub='According to the ABA Journal'))])
SC("By one estimate, some forty thousand people joined. Ponzi bought a mansion in Lexington, and took control of a Boston bank, the Hanover Trust.", 'yacht', 'day', PON(960, e='soft'), au={'warm': .7})
SC("But where was the profit coming from? A newspaper was about to ask.", 'office', 'dim', REP(960, e='det'), au={'mystery': 1, 'tension': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 3 — THE NEWSPAPER =================
CH(3, 'THE NEWSPAPER')
V("On the twenty-fourth of July, nineteen twenty, the Boston Post ran Ponzi on its front page.", 'card', card=C(t='headline', paper='MARKET WATCH DAILY', date='JULY 24, 1920', h='DOUBLES THE MONEY WITHIN THREE MONTHS', sub='50 per cent interest paid in 45 days by Ponzi'), au={'hit': 1, 'tension': .6})
SC("The story put his fortune at eight and a half million dollars. It also asked questions.", 'office', 'day', REP(960, p='hold', e='det'), au={'mystery': .6})
SC("The paper quoted Clarence Barron, the publisher behind The Wall Street Journal.", 'boardroom', 'day', BAR(960), au={'mystery': .6}, hl='CLARENCE BARRON · PUBLISHER')
V("No experienced investor, Barron said, would look twice at a promise of fifty percent in three months.", 'card', card=C(t='quote', q='No man of wide financial or investment experience would look twice at a proposition…', who='— Clarence Barron, Boston Post, 1920'), au={'tension': .6})
SC("The warning did the opposite. Two days later, Ponzi wrote, the line stretched four abreast from City Hall Annex to his door.", 'bankext', 'day', PON(1500, p='point', e='soft'), au={'crowdpanic': .5, 'tension': .6}, fx=['crowdq'], z=1.05, z1=1.2)
SC("That same day, he made a bold move. He would stop taking new money, and let a government auditor examine his books.", 'office', 'day', PON(960, p='point', e='det'), au={'tension': .7, 'hit': .5})
SC("To Ponzi, it was a show of confidence. To his investors, it sounded like a reason to get out.", 'bankext', 'dim', SAVER(960, e='fear'), au={'tension': .8})
SC("The next day, the crowd came for its money. The Post reported that Ponzi paid out more than one million dollars in a single day.", 'bankext', 'red', SAVER(960, p='hold', e='fear'), au={'tension': 1, 'crowdpanic': .7, 'hit': .8}, fx=['crowdq'], z=1.05, z1=1.2,
   cuts=[CUT('card', card=C(t='bignum', v=1000000, cur='$', label='PAID OUT IN ONE DAY', sub='As reported by the Boston Post'))])
SC("Many who cashed out early got back only what they had put in. No profit.", 'bankext', 'day', PON(960, e='soft'), au={'warm': .4, 'mystery': .5})
SC("Reporters asked how the coupons made money. His answer, to the Washington Post: My secret is how to cash the coupons. I do not tell it to anyone.", 'tvstudio', 'dim', PON(600, p='point', e='soft'), au={'mystery': .8},
   cuts=[CUT('card', card=C(t='quote', q='My secret is how to cash the coupons. I do not tell it to anyone.', who='— Ponzi to the Washington Post, July 30, 1920'))])
SC("Then a man who had seen his books from the inside decided to talk.", 'office', 'dim', MCM(960, e='det'), au={'mystery': 1, 'tension': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 4 — THE COLLAPSE =================
CH(4, 'THE COLLAPSE')
SC("William McMasters was a former newspaperman, hired as Ponzi's publicity agent.", 'office', 'day', MCM(960), au={'mystery': .6}, hl='WILLIAM McMASTERS · PUBLICIST')
V("On the second of August, he wrote in the Post that Ponzi was hopelessly insolvent. More than two million dollars in debt, he said, without counting the interest owed.", 'card', card=C(t='headline', paper='THE DAILY LEDGER', date='AUGUST 2, 1920', h='"HOPELESSLY INSOLVENT"', sub="Ponzi's own publicist turns on him"), au={'hit': 1, 'tension': .8})
SC("Ponzi threatened to sue. But the walls were closing.", 'office', 'dim', PON(960, e='fear'), au={'tension': .8},
   cuts=[face(PON(960, e='fear'), 'office', 'dim')])
SC("On the ninth of August, the state bank commissioner told the Hanover Trust to stop paying Ponzi's checks.", 'bankext', 'dim', SU(960, 1000, 1.3, 'point', 0, 'det', v=2), au={'tension': .8, 'hit': .6})
SC("On the eleventh, the Post printed the story he had hidden. His forgery conviction in Montreal, with his old police photos.", 'office', 'red', REP(960, p='hold', e='det'), au={'tension': 1, 'hit': 1},
   cuts=[CUT('card', card=C(t='headline', paper='THE DAILY LEDGER', date='AUGUST 11, 1920', h='PONZI SERVED TIME IN CANADA', sub='Convicted of forgery in Montreal'))])
SC("The next day, the government auditor, Edwin Pride, delivered his numbers. Ponzi was about three million dollars in the red.", 'desk', 'dim', PRIDE(1500, p='point', e='det'), au={'tension': .9, 'hit': .8}, hl='EDWIN PRIDE · AUDITOR')
SC("Later, the figure was revised to seven million. That day, Ponzi was arrested.", 'court', 'red', PON(960, e='fear'), au={'tension': 1, 'hit': 1},
   cuts=[CUT('card', card=C(t='chart', title='THE HOLE, AS COUNTED', pts=[['AUG 2 (McMASTERS)', 2], ['AUG 12 (AUDIT)', 3], ['LATER', 7]], color='down', fmt='raw', unit='M', labels=True, note='US dollars, 1920'))])
V("And the coupons? According to his biographer, a final audit found sixty-one dollars' worth.", 'card', card=C(t='compare', title='TAKEN IN vs COUPONS FOUND', a=['TAKEN IN (EST.)', 15000000], b=['COUPONS FOUND', 61], cur='$', note='Estimate via Smithsonian; coupon figure per biographer Donald Dunn'), au={'tension': 1, 'hit': .9})
SC("Sixty-one dollars. Postal inspectors found that coupon sales around the world were nowhere near big enough to support his story.", 'office', 'dim', PRIDE(960, e='det'), au={'mystery': .8, 'tension': .5})
SC("Ponzi himself later described it plainly. It was, he said, the old game of robbing Peter to pay Paul.", 'prison', 'dim', PON(960, p='sit', e='sad'), au={'mystery': .9},
   cuts=[CUT('card', card=C(t='quote', q='It was the old game of robbing Peter to pay Paul.', who='— Charles Ponzi'))])
V("That is the whole machine. New money comes in. Some of it pays the old investors. No real profit is ever made.", 'card', card=FL('HOW A PONZI SCHEME WORKS', ['New investors pay in', 'Old investors get paid', 'Need more new money', 'Collapse'], endRed=1), au={'tension': .8, 'pops': 1})
SC("When the new money stops, the last people in are left holding the bill.", 'home', 'dim', SAVER(960, p='sit', e='sad'), au={'sad': .8})
SC("Imagine a worker who handed over a year's savings in July, after seeing a neighbor get paid. By August, the office was shut.", 'home', 'dim', SAVER(960, e='fear'), au={'sad': .7, 'tension': .4},
   cuts=[face(SAVER(960, e='sad'), 'home', 'dim')])
V("Note holders got back less than thirty cents on the dollar. And about half a dozen banks crashed in the aftermath, the Hanover Trust among them.", 'card', card=F('THE DAMAGE', [['< 30¢', 'Back per $1 invested'], ['~6 banks', 'Crashed afterwards'], ['$125,000', 'State money in Hanover Trust']]), au={'tension': .9, 'hit': .7})
SC("The Boston Post won the nineteen twenty-one Pulitzer Prize for public service, for, in the board's words, the pricking of the Ponzi financial bubble.", 'tvstudio', 'day', REP(600, e='soft'), au={'warm': .6, 'hit': .4})
SC("But for Ponzi himself, the story was far from over.", 'court', 'dim', PON(960, e='det'), au={'mystery': .9, 'tension': .6, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 5 — THE LONG FALL =================
CH(5, 'THE LONG FALL')
SC("In November nineteen twenty, Ponzi pleaded guilty to using the mails to defraud. He was sentenced to five years in federal prison.", 'court', 'day', PON(960, e='sad'), au={'tension': .8, 'hit': .8}, hl='GUILTY · MAIL FRAUD')
SC("He served about three and a half years. Then Massachusetts wanted him too.", 'prison', 'dim', PON(960, p='sit', e='sad'), au={'mystery': .6})
SC("His lawyers argued he could not be tried by the state while in federal custody. In nineteen twenty-two, the US Supreme Court disagreed.", 'court', 'day', SU(960, 1000, 1.3, 'stand', 0, 'det', v=1), au={'tension': .6},
   cuts=[CUT('card', card=C(t='quote', q='The penitentiary is not a place of sanctuary.', who='— US Supreme Court, Ponzi v. Fessenden, 1922'))])
SC("In nineteen twenty-five, a state court sentenced him to seven to nine years for fraud.", 'court', 'red', PON(960, e='fear'), au={'tension': .9, 'hit': .8})
SC("In the mid nineteen twenties, he also turned up in Florida, selling land under the name Charpon. Much of it was swamp.", 'yacht', 'dim', PON(960, p='point', e='soft'), au={'mystery': .7})
SC("He was convicted there too, jumped bail, and signed on to a ship as a sailor. He was caught in New Orleans.", 'skyline', 'night', PON(960, p='run', e='fear', mv=180), au={'tension': .8, 'run': .4})
V("On the seventh of October, nineteen thirty-four, after his release, the United States deported him to Italy.", 'card', card=C(t='timeline', title='AFTER THE ARREST', items=[['1920', 'Guilty · 5 years'], ['1925', 'State: 7–9 years'], ['1934', 'Deported to Italy'], ['1949', 'Dies in Brazil']], hi=2), au={'tension': .7, 'pops': 1})
SC("His wife, Rose, later divorced him.", 'home', 'night', SAVER(960, e='sad'), au={'sad': .7})
SC("He later moved to Brazil. On the eighteenth of January, nineteen forty-nine, Charles Ponzi died in a charity hospital in Rio de Janeiro.", 'skyline', 'night', PON(960, p='sit', e='sad', s=1.1), au={'sad': .9})
V("The man whose name means millions left just seventy-five dollars. Enough to pay for his burial.", 'card', card=C(t='compare', title="PONZI'S MONEY", a=['TAKEN IN · 1920', 15000000], b=['LEFT AT DEATH', 75], cur='$', note='Estimates via Smithsonian Magazine'), au={'sad': .8, 'hit': .6})
SC("Here is the twist. Ponzi did not invent the scheme.", 'office', 'dim', PON(960, e='det'), au={'mystery': 1, 'hit': .6})
SC("In eighteen ninety-nine, a New York man named William Miller promised five hundred and twenty percent a year, and took in about a million dollars.", 'wallst', 'dim', SU(960, 1000, 1.3, 'point', 0, 'soft', v=3), au={'mystery': .7}, hl='WILLIAM MILLER · 1899')
SC("Ponzi was not the first. He was just so famous that the trick took his name. And it never went away.", 'skyline', 'dim', PON(960, e='soft'), au={'mystery': .8},
   cuts=[CUT('card', card=F('SAME TRICK, NEW NAMES', [['Madoff', 'Wall Street · 2008'], ['MMM', 'Russia and Nigeria'], ['Crypto', 'Guaranteed-yield scams']]))])

# ================= LESSONS / OUTRO =================
SC("So where did the profit come from? It never existed. The only money was the next investor's money.", 'office', 'dim', PON(960, e='sad'), au={'mystery': .9})
V("Lesson one. Always ask where the profit really comes from. If nobody can explain it simply, walk away.", 'card', card=F('3 LESSONS FROM PONZI', [['1', 'Ask where the profit comes from']]), au={'warm': .6, 'pops': 1})
V("Lesson two. Early payouts are not proof. In a Ponzi scheme, paying the first investors is the bait.", 'card', card=F('3 LESSONS FROM PONZI', [['1', 'Ask where the profit comes from'], ['2', 'Early payouts are bait, not proof']]), au={'warm': .6, 'pops': 1})
V("And lesson three. Big, fast, guaranteed returns are a red flag. Check for warnings from regulators and independent reporters before you hand over a cent.", 'card', card=F('3 LESSONS FROM PONZI', [['1', 'Ask where the profit comes from'], ['2', 'Early payouts are bait, not proof'], ['3', 'Guaranteed + fast = red flag']]), au={'warm': .6, 'pops': 1})
SC("Charles Ponzi arrived with two dollars and fifty cents, and left with seventy-five. In between, he gave the world a name for a lie.", 'skyline', 'night', PON(960, e='soft'), au={'mystery': .9, 'sad': .5}, gap=.8)
SC("If you enjoyed this story, subscribe to Dray x finance for a new money story every day. And tell me in the comments: would you have joined that line in nineteen twenty?", 'skyline', 'night', SAVER(960, p='lookup', e='soft'), au={'warm': .6, 'endtail5': 1}, z=1.15, z1=1.3, gap=1.2)
CARD(C(t='sources', lines=['Smithsonian Magazine, "In Ponzi We Trust"', 'US National Archives, Prologue (2010)', 'Smithsonian National Postal Museum', 'ABA Journal; Poynter; WGBH; Mass Moments', 'History.com (William Miller, 1899)']), 4.0, {'warm': .4})
CARD(C(t='blackend'), 1.5, {'silence': 1})

# ---------- extra camera angles so something changes every few seconds in the first 100 s ----------
def ADD(start, *cuts):
    d = next(s for s in S if (s.get('text') or '').startswith(start)); d['cuts'] = d.get('cuts', []) + list(cuts)
ADD('Charles Ponzi was born', CUT('skyline', 'dim', (960, 760, 1.15, 1.35, 0, 0), [PON(960, e='soft')]))
ADD('On the fifteenth of November', face(PON(960, e='soft'), 'skyline', 'day'))
ADD('The hopes took', CUT('tvstudio', 'day', (960, 760, 1.3, 1.5, 0, 0), [PON(960, p='hold', e='soft')]))
ADD('Then he went to Montreal', face(PON(960, e='det'), 'bankext', 'day'))
ADD('There, he was convicted', CUT('court', 'dim', (960, 760, 1.3, 1.5, 0, 0), [PON(960, e='sad')]))
ADD('Soon after', face(PON(960, e='sad'), 'prison', 'dim'))
