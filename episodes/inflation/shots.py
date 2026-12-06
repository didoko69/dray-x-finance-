# Dray x finance — "Why Your Money Buys Less Every Year (Inflation Explained Simply)"
# Sources: see sources.md in this folder.
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
SU = lambda x, y=1000, s=1, p='stand', f=0, e=None, v=0, **k: A('suit', x, y, s, p, f, e, v=v, **k)
WK = lambda x, y=1000, s=1, p='stand', f=0, e=None, v=0, **k: A('worker', x, y, s, p, f, e, v=v, **k)
PX = lambda x, y=1000, s=1, p='stand', f=0, e=None, v=0, **k: A('pax', x, y, s, p, f, e, v=v, **k)
BRAUN = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=3, **k)     # glasses
MARS = lambda x, y=1000, s=1, p='stand', f=0, e='soft', **k: SU(x, y, s, p, f, e, v=0, **k)     # black hair
DAN = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: WK(x, y, s, p, f, e, v=0, **k)       # FT reporter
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
BOARD = [SU(500, 1000, .95, 'sit', 0, 'det', v=1), SU(1420, 1000, .95, 'sit', 1, 'soft', v=2)]

SAVER = lambda x, y=1000, s=1, p='stand', f=0, e='soft', **k: PX(x, y, s, p, f, e, v=1, **k)
F = lambda title, rows, au=None: C(t='facts', title=title, rows=rows)

# ================= COLD OPEN =================
V("In June 2022, grocery prices in America were twelve percent higher than a year earlier. The steepest jump since 1979.", 'card', card=F('JUNE 2022 vs JUNE 2021', [['+12.2%', 'Grocery prices'], ['Since 1979', 'Steepest climb']]), au={'tension': .8, 'hit': .8})
V("Rents were up almost six percent, the most since 1986. Gas touched five dollars a gallon.", 'card', card=F('JUNE 2022 vs JUNE 2021', [['+5.8%', 'Rents · most since 1986'], ['$5', 'Gas, a gallon, mid-June']]), au={'tension': .8, 'hit': .6})


V("Nobody's paycheck had shrunk overnight. The money in their pockets simply bought less.", 'home', 'dim', (960, 560, 1.1, 1.25, 0, 0), [SAVER(960, 1000, 1.0, 'stand', 0, 'sad')], au={'mystery': .7, 'tension': .6})

V("So why does your money buy less every year? And will it ever stop?", 'skyline', 'dim', (960, 700, 1.0, 1.2, 0, -50), au={'mystery': .9, 'tension': .6})
V("In the next ten minutes, you will see what inflation really is, why governments actually want some of it, and what happens when it runs out of control.", 'card', card=F('3 QUESTIONS', [['1', 'What is inflation, really?'], ['2', 'Why does the government want some?'], ['3', 'What if it runs wild?']]), au={'mystery': .8, 'pops': 1}, gap=.8)
CARD(C(t='title', a='YOUR MONEY, SHRINKING'), 2.0, {'hit': 1, 'drop': 1})

# ================= CHAPTER 1 — THE QUIET THIEF =================
CH(1, 'THE QUIET THIEF')
V("Inflation means prices, on average, go up over time. The same money buys less.", 'desk', 'day', (960, 560, 1.0, 1.15, 0, 0), au={'warm': .5, 'mystery': .3})
V("Imagine a basket with the same bread, eggs, gas and rent every month. If the total keeps climbing, that climb is inflation.", 'card', card=C(t='flow', title='THE SHOPPING BASKET IDEA', nodes=['Same basket', 'Price it monthly', 'Total rises', 'That rise = inflation']), au={'warm': .6, 'pops': 1})
V("The United States tracks this with the Consumer Price Index, published every month by the Bureau of Labor Statistics.", 'bankext', 'day', (960, 560, 1.0, 1.15, 0, 0), au={'warm': .5})
V("The latest twelve-month figure published is for September 2026. Prices were up three point seven percent.", 'card', card=F('US PRICES · SEPT 2026 vs SEPT 2025', [['+3.7%', 'All items · BLS'], ['+3.2%', 'Shelter'], ['+2.5%', 'Food']]), au={'tension': .5, 'pops': 1})
V("That sounds small. So here is what it means in dollars.", 'office', 'day', (700, 540, 1.1, 1.3, 0, 0), au={'warm': .4, 'mystery': .4})
V("Think of it like a small leak in a bucket. You never see the water leave. You only notice, much later, that the bucket is lighter.", 'home', 'day', (960, 580, 1.1, 1.3, 0, 0), [SAVER(960, 1000, 1.0, 'stand', 0, 'det')], au={'warm': .4, 'mystery': .4})
V("Something that cost one hundred dollars in September 2025 cost about one hundred and three dollars seventy-four cents a year later.", 'card', card=C(t='compare', title='THE SAME BASKET, ONE YEAR APART', a=['SEPT 2025', 100], b=['SEPT 2026', 103.74], cur='$', note='Calculated from BLS CPI-U index: 324.800 → 336.940', bcol='#c8372d'), au={'tension': .6, 'hit': .5})
V("Nobody sends you a bill for that. Your balance does not drop. That is why inflation is called the quiet thief.", 'home', 'dim', (960, 560, 1.1, 1.25, 0, 0), [SAVER(960, 1000, 1.0, 'stand', 0, 'soft')], au={'mystery': .8, 'tension': .5})
V("Gasoline was the loud part of that year. It rose thirty-four percent, and energy overall rose twenty percent.", 'card', card=F('SEPT 2026 vs SEPT 2025', [['+34.2%', 'Gasoline'], ['+20.4%', 'Energy overall']]), au={'tension': .7, 'hit': .5})
V("Monthly numbers move too. Prices rose zero point six percent in September alone, then zero point four percent, seasonally adjusted, in October.", 'card', card=F('US PRICES · MONTH TO MONTH', [['+0.6%', 'September 2026 · seasonally adjusted'], ['+0.4%', 'October 2026 · seasonally adjusted']]), au={'tension': .5, 'pops': 1})
V("One more detail. October's twelve-month figure was never published.", 'tvstudio', 'dim', (960, 560, 1.1, 1.25, 0, 0), au={'mystery': .8, 'tension': .5})
V("The government had not collected price data in October 2025, during a lapse in funding. So there was nothing to compare against.", 'card', card=F('BLS · OCTOBER 2026 RELEASE', [['No data', 'October 2025 never collected'], ['No 12-month', 'Figure could not be published']]), au={'mystery': .8, 'tension': .6, 'pops': 1})
V("But a bigger question is hiding here. If inflation hurts, why does the government aim for some?", 'wallst', 'dim', (960, 640, 1.0, 1.2, 0, 0), au={'mystery': .9, 'tension': .6, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 2 — THE TWO PERCENT GAME =================
CH(2, 'THE TWO PERCENT GAME')
V("The Federal Reserve has a target. Two percent inflation a year, over the longer run.", 'bankext', 'day', (960, 560, 1.1, 1.0, 0, 0), au={'warm': .5, 'mystery': .4})
V("Its preferred gauge is a slightly different index, called PCE. But the idea is the same. Prices, measured over time.", 'desk', 'day', (960, 560, 1.0, 1.15, 0, 0), au={'warm': .5})
V("It said so openly in January 2012. Before that, many economists believed the Fed had been following an unspoken target for years.", 'card', card=C(t='timeline', title='THE TWO PERCENT TARGET', items=[['1995+', 'Unspoken goal, some argue'], ['JAN 2012', 'Fed adopts an explicit 2% target']], hi=1), au={'warm': .5, 'pops': 1})

V("Why not zero? Economists give three main reasons.", 'boardroom', 'day', (960, 520, 1.0, 1.15, 0, 0), BOARD, au={'mystery': .5})
V("One. Price measures tend to overstate how much quality is stuck in the price, so zero on paper can hide falling prices in practice.", 'card', card=F('WHY NOT ZERO? · ST. LOUIS FED', [['1', 'Price measures can be biased'], ['2', 'Room to cut rates in a recession'], ['3', 'A cushion against deflation']]), au={'warm': .5, 'pops': 1})
V("Two. If rates are already near zero, the Fed has no room to cut them when a recession hits.", 'tradefloor', 'day', (960, 500, 1.0, 1.12, 0, 0), au={'warm': .4, 'cityamb': .4})
V("Three. Deflation, falling prices, is something economists generally fear more than mild inflation.", 'wallst', 'dim', (960, 640, 1.0, 1.2, 0, 0), au={'mystery': .6, 'tension': .4})
V("Deflation sounds good, falling prices. But economists generally consider it more harmful than mild inflation, which is one reason for the cushion.", 'office', 'dim', (960, 560, 1.0, 1.15, 0, 0), [WK(960, 1000, .95, 'stand', 0, 'sad', v=2)], au={'mystery': .6, 'tension': .5})
V("The Fed says two percent supports both jobs and stable prices, and helps people make sound decisions about saving, borrowing and investing.", 'bankext', 'day', (960, 560, 1.0, 1.15, 0, 0), au={'warm': .5})
V("But two percent is not harmless. Run the numbers over a lifetime.", 'tvstudio', 'dim', (960, 560, 1.1, 1.3, 0, 0), au={'tension': .6, 'mystery': .5})
V("At two percent a year, one hundred dollars in cash buys only about sixty-seven dollars' worth after twenty years. That is arithmetic, not a forecast.", 'card', card=C(t='chart', title='$100 IN CASH · BUYING POWER AT 2% INFLATION', pts=[['TODAY', 100], ['10 YRS', 82], ['20 YRS', 67]], color='down', fmt='raw', unit='', labels=True, note='Illustration: 2% a year for 20 years ≈ −33%'), au={'tension': .8, 'hit': .7})
V("That is the deal. A little inflation keeps the economy flexible. The price is paid by people who hold cash.", 'home', 'dim', (960, 560, 1.1, 1.2, 0, 0), [SAVER(960, 1000, 1.0, 'sit', 0, 'sad')], au={'mystery': .7, 'tension': .5, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 3 — WHEN THE DEAL BREAKS =================
CH(3, 'WHEN THE DEAL BREAKS')
V("In 2022, the deal broke. In May, American prices were up eight point six percent in a year.", 'skyline', 'red', (960, 760, 1.1, 1.0, 0, 0), au={'tension': .8, 'hit': .5})
V("Then in June, nine point one percent. The biggest yearly increase since 1981.", 'card', card=C(t='chart', title='US INFLATION · 12-MONTH CHANGE, 2022', pts=[['MAY 2022', 8.6], ['JUN 2022', 9.1]], color='down', fmt='raw', unit='%', labels=True, note='Highest since 1981 · BLS'), au={'tension': .9, 'hit': .8})
V("Airfares were up thirty-four percent. New cars, eleven percent.", 'card', card=F('JUNE 2022 vs JUNE 2021', [['+34%', 'Airfares'], ['+11.4%', 'New cars'], ['+5.9%', 'Core prices, without food and energy']]), au={'tension': .7, 'pops': 1})
V("Rents deserve a closer look. The official rent measure rose five point eight percent. But Redfin reported that new leases averaged two thousand and sixteen dollars a month, up fourteen percent.", 'card', card=F('RENTS · JUNE 2022', [['+5.8%', 'Official CPI rent measure'], ['+14%', 'New leases · Redfin'], ['$2,016', 'Average new-lease rent a month']]), au={'tension': .7, 'pops': 1})
V("The official rent measure rises more slowly than new leases. So new renters felt the jump first.", 'home', 'dim', (960, 560, 1.1, 1.25, 0, 0), [SAVER(960, 1000, 1.0, 'stand', 0, 'sad')], au={'mystery': .6, 'tension': .5})
V("For families living paycheck to paycheck, this was not an abstract number. It was the grocery cart, the rent and the gas tank, all rising together.", 'home', 'dim', fc_=fc(SAVER(960, 1000, 1.0, 'stand', 0, 'sad'), 2.2), au={'mystery': .7, 'tension': .6})
V("Here is the part that surprises people. Rising prices do not automatically mean you are poorer. It depends on what happens to your pay.", 'office', 'day', (960, 560, 1.1, 1.3, 0, 0), au={'mystery': .6, 'tension': .4})
V("If prices rise three point seven percent and your raise is two, you took a pay cut. Even though your paycheck went up.", 'card', card=C(t='compare', title='RAISE vs INFLATION (EXAMPLE)', a=['YOUR RAISE', 2], b=['INFLATION', 3.7], fmt='raw', unit='%', note='A raise smaller than inflation = a pay cut in real terms', bcol='#c8372d'), au={'tension': .8, 'hit': .6})
V("Economists call this the difference between nominal and real. Nominal is the number on the paper. Real is what it buys.", 'tvstudio', 'day', (960, 540, 1.0, 1.12, 0, 0), au={'warm': .5})

V("And that difference matters most when inflation stops being small. Because sometimes it does not just rise. It runs away.", 'wallst', 'red', (960, 640, 1.0, 1.25, 0, 0), au={'tension': .9, 'mystery': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 4 — WHEN IT RUNS AWAY =================
CH(4, 'WHEN IT RUNS AWAY')
V("Zimbabwe, 2008. Prices were rising so fast that the central bank kept printing notes with more and more zeros.", 'skyline', 'night', (960, 800, 1.3, 1.1, 0, 0), au={'mystery': 1, 'tension': .7})
V("According to an estimate by Johns Hopkins economist Steve Hanke, monthly inflation reached seventy-nine point six billion percent in November 2008.", 'card', card=C(t='bignum', v=79.6, cur='', fmt='raw', suf=' BILLION %', label='MONTHLY INFLATION · NOV 2008 · HANKE ESTIMATE', sub='Zimbabwe stopped publishing most data in 2008, so this is an estimate'), au={'tension': 1, 'hit': .9})
V("Back in Zimbabwe, the government had stopped publishing most economic data in 2008. Hanke had to estimate the rate using purchasing power, comparing local prices with the US dollar.", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .8, 'tension': .5})
V("The central bank finally issued a note worth one hundred trillion Zimbabwean dollars, on the sixteenth of January 2009.", 'card', card=C(t='bignum', v=100, cur='', fmt='raw', suf=' TRILLION', label='ZIMBABWE\'S LARGEST NOTE · JAN 16, 2009', sub='Zimbabwean dollars'), au={'tension': .9, 'hit': .8})
V("On its first day in circulation, the BBC reported, it was worth about thirty US dollars.", 'card', card=C(t='bignum', v=30, cur='$', label='WHAT THE NOTE WAS WORTH ON DAY ONE · BBC', sub='About US$30'), au={'tension': .9, 'hit': .8})
V("On the twelfth of April 2009, the government suspended the Zimbabwean dollar altogether. People had already turned to foreign currencies.", 'bankext', 'dim', (960, 560, 1.1, 1.2, 0, 0), au={'sad': .6, 'tension': .5})
V("By 2016, the World Economic Forum noted, Zimbabwe had been running on foreign currency for seven years. Once trust in money breaks, it is very hard to rebuild.", 'bankext', 'dim', (960, 560, 1.1, 1.2, 0, 0), au={'sad': .6, 'mystery': .5})
V("The World Economic Forum later noted that trillion-dollar notes, which would not buy a bus ticket in Zimbabwe, were selling to collectors around the world for hundreds of dollars.", 'card', card=F('AFTER THE COLLAPSE · WORLD ECONOMIC FORUM', [['Then', 'Would not buy a bus ticket'], ['Later', 'Collectors pay hundreds of dollars']]), au={'mystery': .7, 'pops': 1})
V("Zimbabwe is an extreme case. But high inflation is not only history.", 'skyline', 'dim', (960, 700, 1.0, 1.2, 0, -40), au={'mystery': .7, 'tension': .5})
V("In Nigeria, headline inflation was twenty-three point one percent in August 2025. A year later, in August 2026, it had eased to fifteen point four.", 'card', card=C(t='compare', title='NIGERIA · HEADLINE INFLATION, AUGUST', a=['AUG 2025', 23.14], b=['AUG 2026', 15.39], fmt='raw', unit='%', note='National Bureau of Statistics · via Daily Trust'), au={'tension': .6, 'hit': .5})
V("Still, food prices were rising nearly twenty percent a year. For many families, that is the biggest part of the budget.", 'card', card=F('NIGERIA · AUGUST 2026', [['+19.57%', 'Food inflation, year over year'], ['+15.39%', 'Headline inflation']]), au={'tension': .7, 'pops': 1})
V("A year earlier, food inflation in Nigeria had been twenty-five point three percent. It has cooled, but it is still far above the two point five percent rise in US food prices in September.", 'card', card=C(t='compare', title='NIGERIA · FOOD INFLATION, AUGUST', a=['AUG 2025', 25.3], b=['AUG 2026', 19.57], fmt='raw', unit='%', note='National Bureau of Statistics · via Daily Trust'), au={'tension': .6, 'hit': .5})
V("Fifteen percent a year means something that costs one hundred today costs about one hundred and fifteen next year. Wages have to keep chasing.", 'home', 'dim', (960, 560, 1.1, 1.2, 0, 0), [SAVER(960, 1000, 1.0, 'stand', 0, 'sad')], au={'mystery': .7, 'tension': .5, 'drop_after': 1}, gap=.9)
V("Nigeria's government statisticians reported prices rising point seven one percent in the single month of August. In July, the monthly rise was one point five seven percent.", 'card', card=F('NIGERIA · MONTH TO MONTH', [['+1.57%', 'July 2026'], ['+0.71%', 'August 2026']]), au={'tension': .5, 'pops': 1})

# ================= CHAPTER 5 — PROTECTING YOUR MONEY =================
CH(5, 'KEEPING YOUR MONEY ALIVE')
V("So what can an ordinary person do? This is general education, not financial advice. But a few ideas are simple.", 'desk', 'day', (960, 560, 1.0, 1.15, 0, 0), au={'warm': .5})
V("First, know your real return. Subtract inflation from the interest you earn.", 'card', card=C(t='flow', title='REAL RETURN', nodes=['Interest you earn', 'minus inflation', '= what you really gained']), au={'warm': .6, 'pops': 1})
V("A bank can say it pays you four percent. What matters is how much more you can buy at the end of the year.", 'bankext', 'day', (960, 560, 1.0, 1.15, 0, 0), au={'warm': .5})
V("Imagine a savings account paying four percent while prices rise three point seven. Your real gain is about zero point three percent.", 'card', card=C(t='compare', title='REAL RETURN (EXAMPLE)', a=['INTEREST', 4], b=['INFLATION', 3.7], fmt='raw', unit='%', note='Real gain ≈ 0.3% — example numbers', bcol='#c8372d'), au={'warm': .5, 'tension': .4})
V("Second, cash is for emergencies, not for decades. A hundred dollars under the mattress, with inflation at three point seven percent for ten years, buys about sixty-nine dollars' worth.", 'card', card=C(t='chart', title='$100 UNDER THE MATTRESS · AT 3.7% A YEAR', pts=[['TODAY', 100], ['5 YRS', 83], ['10 YRS', 69.5]], color='down', fmt='raw', unit='', labels=True, note='Illustration only — not a prediction'), au={'tension': .8, 'hit': .6})
V("Third, watch your pay. Ask for raises that at least match inflation, because a smaller raise quietly shrinks your life.", 'office', 'day', (960, 560, 1.0, 1.15, 0, 0), [WK(960, 1000, .95, 'stand', 0, 'soft', v=1)], au={'warm': .5})
V("When you hear that wages are up five percent, ask the same question. Five percent more than what? Compare it with the price of the basket.", 'office', 'day', (960, 560, 1.0, 1.15, 0, 0), [WK(960, 1000, .95, 'stand', 0, 'det', v=0)], au={'warm': .5})
V("None of this beats inflation by magic. It just means looking at the number that matters, what your money can buy.", 'skyline', 'dim', (960, 700, 1.0, 1.15, 0, 0), au={'mystery': .6, 'warm': .3})

# ================= LESSONS / OUTRO =================
V("So why does your money buy less every year?", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .8})
V("Lesson one. Inflation is slow and quiet. Cash loses buying power even when the balance never changes.", 'card', card=F('3 LESSONS FROM INFLATION', [['1', 'Cash quietly loses buying power']]), au={'warm': .6, 'pops': 1})
V("Lesson two. Judge every interest rate by what is left after inflation.", 'card', card=F('3 LESSONS FROM INFLATION', [['1', 'Cash quietly loses buying power'], ['2', 'Real return = interest − inflation']]), au={'warm': .6, 'pops': 1})
V("And lesson three. A raise smaller than inflation is a pay cut in disguise.", 'card', card=F('3 LESSONS FROM INFLATION', [['1', 'Cash quietly loses buying power'], ['2', 'Real return = interest − inflation'], ['3', 'Raise < inflation = pay cut']]), au={'warm': .6, 'pops': 1})
V("Prices rise a little every year. The only question is whether your money rises with them.", 'home', 'dim', (960, 560, 1.1, 1.3, 0, 0), [SAVER(960, 1000, 1.0, 'stand', 0, 'soft')], au={'mystery': .9, 'sad': .5}, gap=.8)
V("If you enjoyed this story, subscribe to Dray x finance for a new money story every day. And tell me in the comments: what is one price that shocked you this year?", 'skyline', 'night', (960, 700, 1.0, 1.1, 0, 0), au={'warm': .6, 'endtail5': 1}, gap=1.2)
CARD(C(t='sources', lines=['US Bureau of Labor Statistics, CPI releases Sept and Oct 2026', 'AP / PBS NewsHour and Axios, July 13, 2022', 'Federal Reserve and St. Louis Fed on the 2% target', 'Johns Hopkins Magazine; BBC via Wikipedia (Zimbabwe)', 'Nigeria NBS figures via Daily Trust and Nairametrics']), 4.0, {'warm': .4})
CARD(C(t='blackend'), 1.5, {'silence': 1})
