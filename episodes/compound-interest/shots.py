# Dray x finance — "Why Starting at 20 Beats Starting at 30 (The Math Is Brutal)"
# Sources: see sources.md in this folder. Emma and Leo are fictional illustrations.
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

BOARD = [SU(500, 1000, .95, 'sit', 0, 'det', v=1), SU(1420, 1000, .95, 'sit', 1, 'soft', v=2)]
EMMA = lambda x, y=1000, s=1, p='stand', f=0, e='soft', **k: SU(x, y, s, p, f, e, v=4, **k)
LEO = lambda x, y=1000, s=1, p='stand', f=1, e='soft', **k: SU(x, y, s, p, f, e, v=3, **k)
BOTH = lambda ee='soft', le='soft': [EMMA(600, 1000, 1.0, 'stand', 0, ee), LEO(1320, 1000, 1.0, 'stand', 1, le)]

# ================= COLD OPEN =================
V("Two people invest the exact same two hundred dollars a month. One stops after ten years. The other keeps going for thirty-five. And the one who stopped ends up with more money.", 'card', card=C(t='compare', title='SAME $200 A MONTH · SAME RETURN · AT AGE 65', a=['SAVED FOR 10 YEARS', 398308], b=['SAVED FOR 35 YEARS', 360211], cur='$', note='Hypothetical: 7% a year, compounded monthly'), au={'tension': .8, 'hit': .8})
V("The first person put in twenty-four thousand dollars. The second put in eighty-four thousand.", 'card', card=C(t='compare', title='MONEY THEY ACTUALLY PUT IN', a=['EMMA · 10 YEARS', 24000], b=['LEO · 35 YEARS', 84000], cur='$', note='$200 a month'), au={'tension': .8, 'hit': .7})
V("So is it better to start investing at twenty, or at thirty? The answer is not even close.", 'office', 'dim', fc_=fc(EMMA(960, 1000, 1.0, 'stand', 0, 'soft'), 2.2, 2.5), au={'mystery': .8, 'tension': .6})
V("And it has nothing to do with being smart, or lucky, or rich.", 'skyline', 'day', (960, 700, 1.0, 1.2, 0, -40), au={'mystery': .7, 'tension': .5})
V("Here are the three questions this video answers.", 'card', card=C(t='facts', title='3 QUESTIONS', rows=[['1', 'How can less money in beat more money in?'], ['2', 'What does waiting ten years really cost?'], ['3', 'What if the market crashes?']]), au={'mystery': .8, 'pops': 1}, gap=.6)
CARD(C(t='title', a='THE MATH OF STARTING EARLY'), 2.0, {'hit': 1, 'drop': 1})

# ================= CHAPTER 1 — EMMA AND LEO =================
CH(1, 'EMMA AND LEO')
V("Meet Emma and Leo. They are fictional, but their numbers are real math.", 'office', 'day', (960, 600, 1.0, 1.15, 0, 0), BOTH(), hl='EMMA & LEO · FICTIONAL', au={'warm': .6, 'mystery': .3})
V("Think of them as twins separated by a single decision. One decision costs very little. The other costs a fortune, and neither of them will notice it at the time.", 'office', 'day', (960, 600, 1.0, 1.15, 0, 0), BOTH(), au={'warm': .6, 'mystery': .4})
V("Both want to retire at sixty-five. Both can afford exactly two hundred dollars a month.", 'desk', 'day', (960, 540, 1.1, 1.3, 0, 0), au={'warm': .6, 'mystery': .3})
V("Emma starts at twenty. She invests for ten years, until she turns thirty. Then she stops, and never adds another dollar.", 'wallst', 'day', (960, 700, 1.1, 1.0, 0, 0), [EMMA(960, 1000, .9, 'walk', 0, 'soft')], au={'warm': .7, 'crowd': .3})
V("Leo does the opposite. He spends his twenties on other things, and starts at thirty. But he never stops. He invests every month for thirty-five years.", 'wallst', 'dim', (960, 700, 1.1, 1.0, 0, 0), [LEO(960, 1000, .9, 'walk', 1, 'soft')], au={'warm': .5, 'mystery': .4})
V("To keep this simple, we use seven percent a year, with interest added every month.", 'card', card=C(t='facts', title='THE RULES OF THE EXPERIMENT', rows=[['$200', 'Invested every month'], ['7%', 'A year, compounded monthly'], ['65', 'Age when we check the balance']]), au={'warm': .6, 'pops': 1})
V("Why seven percent? McKinsey calculated that the S&P 500 returned an average of six point eight percent a year after inflation, from nineteen ninety-six to mid twenty twenty-two.", 'card', card=C(t='bignum', v=6.8, cur='', label='S&P 500 AVERAGE YEARLY RETURN AFTER INFLATION', sub='McKinsey, 1996 to mid-2022 · 9% before inflation', fmt='raw', suf='%'), au={'tension': .5, 'hit': .5})
V("It also cites research that stocks have returned between six and a half and seven percent after inflation since about eighteen hundred. So these numbers are roughly in today's money.", 'tradefloor', 'day', (960, 520, 1.0, 1.15, 0, 0), au={'warm': .5, 'mystery': .4})
V("Why after inflation? Because a dollar in forty years will buy less than a dollar today. Using the return after inflation keeps the final numbers closer to what the money could actually buy.", 'desk', 'day', (700, 540, 1.1, 1.3, 0, 0), au={'warm': .5, 'mystery': .4})
V("That is an assumption, not a promise. We will come back to what it hides.", 'office', 'dim', (960, 600, 1.0, 1.15, 0, 0), BOTH('soft', 'det'), au={'mystery': .8, 'tension': .5, 'drop_after': 1}, gap=.8)

# ================= CHAPTER 2 — HOW COMPOUNDING WORKS =================
CH(2, 'HOW COMPOUNDING WORKS')
V("The Consumer Financial Protection Bureau explains it in one line. Compound interest is when you earn interest on the money you saved, and on the interest you earned along the way.", 'card', card=C(t='quote', q='You earn interest on the money you\'ve saved and on the interest you earn along the way.', who='— Consumer Financial Protection Bureau'), au={'warm': .5, 'hit': .5})
V("Its example is simple. Start with one thousand dollars, earning five percent a year.", 'desk', 'day', (700, 540, 1.1, 1.3, 0, 0), au={'warm': .5, 'mystery': .3})
V("After one year you have one thousand and fifty dollars. After two years, one thousand, one hundred and two dollars and fifty cents.", 'card', card=C(t='chart', title='$1,000 AT 5% A YEAR', pts=[['START', 1000], ['YEAR 1', 1050], ['YEAR 2', 1102.5]], color='up', cur='$', note='CFPB example · year 2 earns $52.50, not $50'), au={'warm': .6, 'pops': .8})
V("That extra two dollars and fifty cents is interest earning interest. It looks tiny. But it repeats, again and again, and it grows.", 'vault', 'day', (960, 560, 1.0, 1.12, 0, 0), au={'warm': .5, 'mystery': .4})
V("Think of a snowball rolling downhill. The first turns add almost nothing. The last turns add more snow than all the earlier ones together.", 'skyline', 'day', (960, 700, 1.1, 1.3, 0, -50), au={'mystery': .6, 'warm': .4})
V("At seven percent, compounded monthly, money roughly doubles every ten years.", 'card', card=C(t='bignum', v=2.01, cur='x', label='WHAT $1 BECOMES IN 10 YEARS AT 7%', sub='Compounded monthly · our calculation', fmt='raw'), au={'tension': .6, 'hit': .6})
V("That is the secret behind the paradox. It is not about how much you put in. It is about how long each dollar gets to grow.", 'office', 'day', fc_=fc(EMMA(960, 1000, 1.0, 'stand', 0, 'soft'), 2.2, 2.5), au={'warm': .6, 'mystery': .4})
V("You have probably heard that Albert Einstein called compound interest the eighth wonder of the world.", 'tvstudio', 'dim', (960, 540, 1.0, 1.15, 0, 0), au={'mystery': .7, 'tension': .4})
V("There is no evidence that he ever said it. The quote researcher Quote Investigator found the earliest close match in an unsigned savings and loan advertisement, in a Cleveland newspaper in nineteen twenty-five.", 'card', card=C(t='quote', q='The Eighth Wonder of the World is compound interest.', who='— Unsigned ad, Cleveland Plain Dealer, April 27, 1925'), au={'mystery': .8, 'hit': .6})
V("The first link to Einstein it found was in nineteen eighty-eight. The math is real. The famous quote is a myth.", 'tvstudio', 'dim', (960, 540, 1.1, 1.25, 0, 0), au={'mystery': .8, 'tension': .5, 'drop_after': 1}, gap=.8)

# ================= CHAPTER 3 — THE RACE TO 65 =================
CH(3, 'THE RACE TO 65')
V("Now let us run the race. At thirty, Emma has put in twenty-four thousand dollars. Thanks to compounding, her account holds thirty-four thousand, six hundred.", 'bankext', 'day', (960, 600, 1.0, 1.12, 0, 0), [EMMA(960, 1000, 1.0, 'stand', 0, 'soft')], au={'warm': .6, 'mystery': .4})
V("Leo has nothing yet. He is just getting started.", 'office', 'dim', fc_=fc(LEO(960, 1000, 1.0, 'stand', 0, 'det'), 2.2, 2.5), au={'mystery': .6, 'tension': .5})
V("At forty, Emma has not added a single dollar for ten years. But her balance has doubled to about sixty-nine thousand, six hundred.", 'card', card=C(t='compare', title='AT AGE 40', a=['EMMA · STOPPED AT 30', 69568], b=['LEO · 10 YEARS IN', 34617], cur='$', note='$200 a month · 7% compounded monthly'), au={'tension': .7, 'hit': .6})
V("At fifty, Emma is still ahead. Leo has now been saving for twenty years. She has stopped for twenty.", 'card', card=C(t='compare', title='AT AGE 50', a=['EMMA · STOPPED AT 30', 139809], b=['LEO · 20 YEARS IN', 104185], cur='$', note='Leo has put in $48,000. Emma $24,000.'), au={'tension': .7, 'hit': .6})
V("At sixty, the gap is smaller. But Emma is still ahead, with a balance of about two hundred and eighty-one thousand dollars.", 'card', card=C(t='compare', title='AT AGE 60', a=['EMMA · PAID IN $24,000', 280968], b=['LEO · PAID IN $72,000', 243994], cur='$', note='Leo has now paid in three times as much'), au={'tension': .8, 'hit': .6})
V("He is catching up, but he is still behind. Emma, with her ten years of savings, is still ahead.", 'office', 'dim', (960, 600, 1.0, 1.15, 0, 0), BOTH('soft', 'det'), au={'tension': .8})
V("Then comes sixty-five. Emma's account holds about three hundred and ninety-eight thousand dollars. Leo's holds about three hundred and sixty thousand.", 'card', card=C(t='compare', title='AT AGE 65', a=['EMMA · PAID IN $24,000', 398308], b=['LEO · PAID IN $84,000', 360211], cur='$', note='Leo put in $60,000 more and still finishes about $38,000 behind'), au={'tension': 1, 'hit': 1})
V("Leo put in sixty thousand dollars more of his own money. And he still finishes about thirty-eight thousand dollars behind.", 'office', 'red', fc_=fc(LEO(960, 1000, 1.0, 'stand', 0, 'fear'), 2.3, 2.6), au={'tension': .9, 'hit': .6})
V("Here is why. Emma's deposits get thirty-five to forty-five years to grow. Leo's deposits get anywhere from thirty-five years down to almost none.", 'card', card=C(t='flow', title='WHY THE EARLY MONEY WINS', nodes=['Emma pays in at 20 to 30', 'Her money then grows 35 more years', 'Interest earns interest again and again', 'About 11.5x growth on her age-30 balance'], endRed=0), au={'mystery': .7, 'pops': 1})
V("And if growth were zero? Then Leo wins easily, eighty-four thousand to twenty-four thousand. Compounding is the only reason the race flips.", 'card', card=C(t='compare', title='IF THERE WAS NO GROWTH AT ALL', a=['EMMA', 24000], b=['LEO', 84000], cur='$', note='0% return · for comparison only'), au={'mystery': .8, 'drop_after': 1}, gap=.8)

# ================= CHAPTER 4 — THE BRUTAL NUMBER =================
CH(4, 'THE BRUTAL NUMBER')
V("Now for the part that hurts. Imagine a third person. Call her Emma, too, but one who never stops. She invests two hundred dollars a month from twenty to sixty-five.", 'wallst', 'day', (960, 700, 1.1, 1.0, 0, 0), [EMMA(960, 1000, .9, 'walk', 0, 'soft')], au={'warm': .6, 'mystery': .4})
V("That is forty-five years, and one hundred and eight thousand dollars paid in. At sixty-five, she has about seven hundred and fifty-nine thousand dollars.", 'card', card=C(t='bignum', v=758519, cur='$', label='$200 A MONTH · AGES 20 TO 65', sub='$108,000 paid in · 7% compounded monthly'), au={'tension': .7, 'hit': .8})
V("Leo, starting ten years later, ends with three hundred and sixty thousand. Same monthly amount. Same return. Ten years of delay.", 'card', card=C(t='compare', title='START AT 20 VS START AT 30', a=['START AT 20', 758519], b=['START AT 30', 360211], cur='$', note='Same $200 a month · same 7% · all the way to 65'), au={'tension': .9, 'hit': .9})
V("The cost of waiting ten years is about three hundred and ninety-eight thousand dollars. More than half of the entire pile.", 'card', card=C(t='bignum', v=398308, cur='$', label='THE PRICE OF WAITING 10 YEARS', sub='More than half of what starting at 20 would have produced'), au={'tension': 1, 'hit': 1})
V("Look at that number again. It is exactly what Emma's first ten years produced by themselves. The first decade is the most valuable one you will ever have.", 'office', 'red', fc_=fc(LEO(960, 1000, 1.0, 'stand', 0, 'fear'), 2.3, 2.6), au={'tension': .9, 'hit': .6})
V("Now picture a twenty-year-old who says: I will start when I earn more. It sounds sensible. Ten years later, the salary is higher. But the best ten years of growth are already gone.", 'office', 'dim', fc_=fc(EMMA(960, 1000, 1.0, 'stand', 0, 'sad'), 2.2, 2.5), au={'sad': .6, 'mystery': .4})
V("And the delay compounds, too. Starting at thirty-one instead of thirty would leave Leo with about three hundred and thirty-four thousand.", 'card', card=C(t='facts', title='WHAT YOUR START AGE DOES TO $200 A MONTH', rows=[['$524,963', 'Start at 25'], ['$360,211', 'Start at 30'], ['$333,615', 'Start at 31']]), au={'tension': .8, 'pops': 1})
V("One extra year of waiting, about twenty-seven thousand dollars gone. For two hundred dollars a month.", 'desk', 'dim', (700, 540, 1.1, 1.3, 0, 0), au={'tension': .8, 'drop_after': 1}, gap=.8)

V("What if two hundred dollars is too much? The math scales evenly. Half the amount gives half the result.", 'desk', 'day', (700, 540, 1.1, 1.3, 0, 0), au={'warm': .6, 'mystery': .3})
V("A hundred dollars a month from age twenty grows to about three hundred and seventy-nine thousand. The same hundred dollars from age thirty grows to about one hundred and eighty thousand.", 'card', card=C(t='compare', title='ONLY $100 A MONTH', a=['START AT 20', 379260], b=['START AT 30', 180106], cur='$', note='Same 7% compounded monthly · age 65 · hypothetical'), au={'warm': .6, 'hit': .6}, gap=.8)

# ================= CHAPTER 5 — THE CATCH =================
CH(5, 'THE CATCH')
V("Now let us be honest about what these numbers hide. Seven percent is an average. Nobody gets seven percent every year.", 'tradefloor', 'dim', (960, 520, 1.0, 1.15, 0, 0), au={'mystery': .7, 'tension': .6})
V("McKinsey notes that the S&P 500 declined in two thousand, two thousand and one, and two thousand and two. Then it fell thirty-seven percent in two thousand and eight.", 'card', card=C(t='facts', title='THE BUMPY ROAD · S&P 500', rows=[['2000-02', 'Three yearly declines in a row'], ['-37%', 'Fall in 2008'], ['5', 'Down years from 1996 to mid-2022']]), au={'tension': .9, 'hit': .7})
V("Over those twenty-six years, it declined in only five of them. But imagine being twenty-two years old and watching your account lose more than a third.", 'tradefloor', 'red', (960, 520, 1.1, 1.25, 0, 0, 2), fx=['redtick'], au={'tension': 1, 'hit': .6})
V("Many people sell at that moment. And that breaks the plan. The whole experiment only works if the money stays invested.", 'office', 'red', fc_=fc(EMMA(960, 1000, 1.0, 'stand', 0, 'fear'), 2.3, 2.6), au={'tension': 1, 'tick': .6})
V("There is another catch. Fees and taxes can take a part of the return, and the real future is not a straight line. These numbers show how compounding works. They are not a forecast, and not personal advice.", 'boardroom', 'dim', (960, 520, 1.0, 1.15, 0, 0), au={'mystery': .7, 'tension': .5, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 6 — IF YOU ARE 30 OR OLDER =================
CH(6, 'IF YOU ARE ALREADY 30')
V("If you are thirty or older, this is not a reason to panic. Leo still turned eighty-four thousand dollars into three hundred and sixty thousand.", 'office', 'day', (960, 600, 1.0, 1.15, 0, 0), BOTH('soft', 'soft'), au={'warm': .7, 'mystery': .3})
V("The lesson is not that it is too late. The lesson is that the best time was earlier, and the second best time is today.", 'skyline', 'day', (960, 700, 1.0, 1.15, 0, -40), au={'warm': .7, 'mystery': .3})
V("In the United States, the IRS set the twenty twenty-six limit for employer plans like a 401k at twenty-four thousand, five hundred dollars a year, and for an IRA at seven thousand, five hundred.", 'card', card=C(t='facts', title='2026 RETIREMENT ACCOUNT LIMITS (U.S.)', rows=[['$24,500', '401(k) employee limit'], ['$7,500', 'IRA limit'], ['$2,400', 'A year, if you invest $200 a month']]), au={'warm': .6, 'pops': 1})
V("This is not personal advice. Fees, taxes and the type of account all matter, and they differ for every person. Check them before you choose where to put the money.", 'boardroom', 'dim', (960, 520, 1.0, 1.15, 0, 0), au={'mystery': .6, 'tension': .3})
V("So two hundred dollars a month fits far below the limits. You do not need a large amount. You need to begin.", 'office', 'day', fc_=fc(LEO(960, 1000, 1.0, 'stand', 0, 'soft'), 2.2, 2.5), au={'warm': .7, 'mystery': .3, 'drop_after': 1}, gap=.7)

# ================= LESSONS / OUTRO =================
V("So what should you take from Emma and Leo?", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), BOTH(), au={'mystery': .8})
V("Lesson one. Start now, even with a small amount. The first years are the most valuable ones, because they have the longest time to grow.", 'card', card=C(t='facts', title='3 LESSONS FROM EMMA AND LEO', rows=[['1', 'Start now, even small']]), au={'warm': .6, 'pops': 1})
V("Lesson two. Do not stop. Time in the market matters more than the size of any single deposit. Automate it, so it happens without a decision.", 'card', card=C(t='facts', title='3 LESSONS FROM EMMA AND LEO', rows=[['1', 'Start now, even small'], ['2', 'Never stop, automate it']]), au={'warm': .6, 'pops': 1})
V("And lesson three. Expect crashes, and stay invested through them. The plan only works for people who are still there at the end.", 'card', card=C(t='facts', title='3 LESSONS FROM EMMA AND LEO', rows=[['1', 'Start now, even small'], ['2', 'Never stop, automate it'], ['3', 'Stay invested through crashes']]), au={'warm': .6, 'pops': 1})
V("Money does not reward the person who puts in the most. It rewards the person who starts first, and lets time do the heavy lifting.", 'vault', 'dim', (300, 460, 1.0, 1.5, 0, 0), au={'mystery': .9, 'sad': .4}, gap=.8)
V("If you enjoyed this, subscribe to Dray x finance for new money stories every day. And tell me in the comments: how old were you when you started investing?", 'skyline', 'night', (960, 700, 1.0, 1.1, 0, 0), au={'warm': .6, 'endtail5': 1}, gap=1.2)
CARD(C(t='sources', lines=['McKinsey: Markets will be markets, S&P 500 long-term returns, Aug 2022', 'Quote Investigator: The Eighth Wonder of the World Is Compound Interest', 'Consumer Financial Protection Bureau: How does compound interest work?', 'IRS: 401(k) and IRA limits for 2026, IR-2025-111', 'Emma and Leo are fictional. All projections are our own hypothetical math.']), 4.0, {'warm': .4})
CARD(C(t='blackend'), 1.5, {'silence': 1})
