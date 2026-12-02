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
LEESON = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=3, **k)
BANKER = lambda x, y=1000, s=1, p='stand', f=0, e='fear', v=0, **k: SU(x, y, s, p, f, e, v=v, **k)
JUDGE = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=2, **k)
TRADERS = [BANKER(500 + i * 220, 1000, .85, 'stand', i % 2, 'fear', v=i % 5) for i in range(5)]
F3 = lambda title, rows: C(t='facts', title=title, rows=rows)
JACK = lambda x, y=1000, s=1, p='stand', f=0, e='soft', **k: SU(x, y, s, p, f, e, v=1, **k)
CROWD = [PX(450 + i * 260, 1000, .85, 'stand', i % 2, 'soft', v=i % 3) for i in range(6)]
PAY = 'LOTTERY'

# ================= COLD OPEN =================
V("On Christmas Day, 2002, a man in West Virginia won three hundred and fourteen million dollars. Years later, he told a reporter: I wish I'd torn that ticket up.", 'card', card=C(t='bignum', v=3.149e8, cur='$', label='POWERBALL JACKPOT · CHRISTMAS DAY 2002', sub='Jack Whittaker · West Virginia Encyclopedia'), au={'tension': .8, 'hit': .8}, gap=.1)
V("Why do lottery winners go broke? Does it really happen? And how many actually lose it all?", 'street', 'dim', (960, 540, 1.0, 1.2, 0, 0, 2), CROWD[:4], fx=['moneyrain'], au={'tension': .8, 'mystery': .6})
V("His name was Jack Whittaker. And his story is the one people point to whenever they say that lottery money is cursed.", 'home', 'warm', fc_=fc(JACK(960, 1000, 1.0, 'stand', 0, 'soft'), 2.2, 2.5), hl='JACK WHITTAKER · POWERBALL WINNER', au={'mystery': .8, 'tension': .5})
V("Three questions. What happened to Jack Whittaker? Do most lottery winners really go broke? And where does that famous seventy percent number come from?", 'card', card=F3('3 QUESTIONS', [['1', 'What happened to Jack Whittaker?'], ['2', 'Do most winners really go broke?'], ['3', 'Where does the 70% come from?']]), au={'tension': .7, 'pops': 1})
V("The answer to the last one is not what you think. This is the story of the lottery curse.", 'prison', 'dim', fc_=fc(JACK(960, 1000, 1.0, 'stand', 0, 'sad'), 2.2), au={'mystery': .8, 'tension': .5, 'drop_after': 1}, gap=.7)
CARD(C(t='title', a='THE LOTTERY CURSE'), 2.0, {'hit': 1, 'drop': 1})

# ================= CHAPTER 1 — THE WINNING TICKET =================
CH(1, 'THE WINNING TICKET')
V("On Christmas Eve, Jack Whittaker bought a Quick Pick Powerball ticket at a supermarket in Hurricane, West Virginia.", 'aisle', 'day', (960, 560, 1.1, 1.25, 0, 0), [JACK(960, 1000, 1.0, 'stand', 0, 'soft')], au={'warm': .5, 'mystery': .4})
V("The next morning, Christmas Day, he learned that the ticket had won. The jackpot was three hundred and fourteen point nine million dollars.", 'home', 'warm', fc_=fc(JACK(960, 1000, 1.0, 'stand', 0, 'soft'), 2.0, 2.4), fx=['moneyrain'], au={'warm': .6, 'hit': .5})
V("But that is not what he received. A jackpot like this is paid out over many years. Winners can choose a smaller lump sum instead.", 'tvstudio', 'day', (960, 540, 1.0, 1.1, 0, 0), au={'mystery': .5, 'warm': .4})
V("Whittaker took the cash. Before taxes, that was about one hundred and seventy million dollars. After taxes, one hundred and thirteen million.", 'card', card=C(t='chart', title='ONE WIN, THREE NUMBERS', pts=[['JACKPOT', 3.149e8], ['CASH BEFORE TAX', 1.705e8], ['CASH AFTER TAX', 1.134e8]], color='down', cur='$', note='Wikipedia; West Virginia Encyclopedia · lump-sum figures rounded'), au={'tension': .7, 'hit': .7})
V("Still, it was an enormous fortune. And Whittaker said he wanted to share it. He pledged ten percent to Christian charities, mostly churches.", 'bankext', 'day', (960, 560, 1.1, 1.25, 0, 0), au={'warm': .6})
V("ABC News later reported that he gave at least fifty million dollars worth of houses, cars and cash to other people and causes.", 'card', card=C(t='bignum', v=5e7, cur='$', label='GIVEN AWAY · AT LEAST', sub='ABC News, April 2007'), au={'warm': .5, 'hit': .6})
V("Fifteen million of it paid to build two churches. He set up a foundation just to handle the requests.", 'card', card=C(t='facts', title='WHITTAKER GAVE', rows=[['$15M', 'To build two churches'], ['$50M+', 'In houses, cars and cash'], ['1', 'Foundation set up for requests']]), au={'warm': .5, 'pops': 1})
V("Now imagine you are in that small town. Everyone knows you won. Everyone knows your name, and who you are. And everyone has a reason to ask.", 'street', 'day', (960, 560, 1.0, 1.15, 0, 0), CROWD[:5], au={'mystery': .7, 'tension': .5})
V("It is easy to say what you would do with that much money. It is much harder when strangers, friends and relatives all want a share of it.", 'street', 'dim', (960, 560, 1.0, 1.15, 0, 0), CROWD[:5], au={'mystery': .7, 'tension': .6})
V("And the requests were only the beginning.", 'home', 'dim', fc_=fc(JACK(960, 1000, 1.0, 'stand', 0, 'det'), 2.2, 2.5), au={'tension': .8, 'mystery': .6, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 2 — WHEN EVERYONE KNOWS YOUR NAME =================
CH(2, 'WHEN EVERYONE KNOWS YOUR NAME')
V("By 2007, Whittaker told ABC News that more than four hundred legal claims had been made against him or his companies.", 'card', card=C(t='bignum', v=400, cur='', label='LEGAL CLAIMS · HE SAID · OVER', sub='ABC News, April 2007', fmt='raw', suf='+'), au={'tension': .8, 'hit': .7})
V("His attorney said he had spent at least three million dollars just defending against lawsuits.", 'court', 'dim', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .7, 'mystery': .5})
V("To be fair, a legal claim is not a verdict. The sources I found do not report the outcome of most of these cases. But the pressure was real, and it was constant.", 'court', 'dim', (960, 560, 1.0, 1.12, 0, 0), au={'tension': .7, 'mystery': .5})
V("There were thefts too. According to reports, cash was stolen from his parked car in 2003, and again in 2004.", 'parking', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'tension': .8, 'mystery': .6})
V("A casino in Atlantic City sued him over one and a half million dollars in bounced checks, covering gambling losses. Whittaker countersued. The sources I found do not report how that case ended.", 'card', card=C(t='headline', paper='MARKET WATCH DAILY', date='LAWSUIT', h='CASINO SUES POWERBALL WINNER', sub='$1.5M in bounced checks alleged · he countersued'), au={'tension': .8, 'hit': .6})
V("And then came the family losses. In December 2004, his granddaughter, Brandi Bragg, was found dead. She was seventeen. The cause of death was undetermined, and no one was charged.", 'home', 'night', fc_=fc(JACK(960, 1000, 1.0, 'stand', 0, 'sad'), 2.2, 2.5), au={'sad': .8, 'tension': .5})
V("In 2009, his daughter, Brandi's mother, also died.", 'home', 'night', (960, 560, 1.0, 1.15, 0, 0), [JACK(960, 1000, 1.0, 'sit', 0, 'sad')], au={'sad': .8})
V("Nobody can say how much of this was caused by the money. But Whittaker himself drew a line between his win and his pain.", 'prison', 'dim', (960, 560, 1.0, 1.12, 0, 0), au={'sad': .6, 'tension': .5})
V("In that 2007 interview, he said it plainly.", 'tvstudio', 'dim', (960, 540, 1.0, 1.1, 0, 0), au={'mystery': .6})
V("I wish I'd torn that ticket up. He added: I think there is no control for greed.", 'card', card=C(t='quote', q="I wish I'd torn that ticket up.", who='— Jack Whittaker, ABC News, 2007'), au={'tension': .8, 'hit': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 3 — THE 70% MYTH =================
CH(3, 'THE 70% MYTH')
V("You have probably heard this number. Seventy percent of lottery winners go broke within a few years.", 'card', card=C(t='bignum', v=70, cur='', label='THE FAMOUS CLAIM · WINNERS WHO GO BROKE', sub='Repeated by news organizations for years', fmt='raw', suf='%'), au={'tension': .8, 'hit': .7})
V("News organizations attributed it to the National Endowment for Financial Education, a US non-profit. So where did the number come from?", 'office', 'day', (960, 600, 1.0, 1.15, 0, 0), [WK(960, 1000, 1.0, 'stand', 0, 'det', v=1)], au={'mystery': .7, 'tension': .5})
V("In January 2018, the organization answered. It said the statistic was not backed by its research, nor could it be confirmed.", 'card', card=C(t='quote', q='This statistic is not backed by research from NEFE, nor can it be confirmed by the organization.', who='— NEFE, 12 January 2018'), au={'tension': .8, 'hit': .7})
V("Its best guess was this. In 2001, it held a meeting of experts about life-changing events. It is believed that one participant said the seventy percent figure.", 'boardroom', 'day', (960, 520, 1.0, 1.15, 0, 0), [BANKER(500, 1000, .95, 'sit', 0, 'soft', v=1), BANKER(1420, 1000, .95, 'sit', 1, 'soft', v=3)], au={'tension': .6, 'mystery': .6})
V("That statement, it said, was made independently and without verification.", 'card', card=C(t='flow', title='HOW THE 70% SPREAD', nodes=['2001: one remark', 'Attributed to NEFE', 'Repeated in the news', 'Never verified'], endRed=1), au={'tension': .8, 'pops': 1})
V("So the most famous number about lottery winners may come from one unverified remark. And that is the twist.", 'card', card=C(t='facts', title='THE 70% CLAIM', rows=[['2001', 'Believed to be one remark at a meeting'], ['2018', 'NEFE: cannot be confirmed'], ['2026', 'Statement still online']]), au={'tension': .9, 'hit': .8, 'pops': 1})
V("Why did it spread? Because it is simple, it is scary, and it fits a lesson people like to hear. A good story travels faster than a checked fact.", 'street', 'dim', (960, 560, 1.0, 1.15, 0, 0), CROWD[:3], au={'mystery': .6, 'tension': .5})
V("But that does not mean winners are always fine. Because when researchers looked at real winners, they found something uncomfortable.", 'tradefloor', 'dim', (960, 520, 1.0, 1.15, 0, 0), au={'tension': .8, 'mystery': .6, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 4 — WHAT THE DATA SHOWS =================
CH(4, 'WHAT THE DATA SHOWS')
V("The researchers noted that lottery players are far more typical than many people think. Research from 2005 showed that more than half of American adults had played the lottery in the past year.", 'store', 'day', (960, 560, 1.0, 1.15, 0, 0), CROWD[:3], au={'mystery': .5})
V("Three researchers, Scott Hankins, Mark Hoekstra and Paige Marta Skiba, studied Florida lottery winners.", 'office', 'day', (960, 600, 1.0, 1.15, 0, 0), [WK(700, 1000, .95, 'stand', 0, 'soft', v=0), WK(1220, 1000, .95, 'stand', 1, 'soft', v=2)], au={'mystery': .6})
V("They looked at almost thirty-five thousand winners of the Fantasy 5 game, between April 1993 and November 2002.", 'card', card=C(t='bignum', v=35000, cur='', label='FLORIDA FANTASY 5 WINNERS · ALMOST', sub='Winners of more than $600 · Vanderbilt University, 2009', fmt='raw'), au={'tension': .6, 'hit': .6})
V("In the five years after winning, almost two thousand of them were linked to a bankruptcy.", 'card', card=C(t='compare', title='FLORIDA WINNERS, 5 YEARS AFTER', a=['WINNERS', 35000], b=['BANKRUPTCY', 2000], fmt='raw', note='Both figures are "almost" · Vanderbilt University, 2009'), au={'tension': .8, 'hit': .7})
V("So most winners did not go bankrupt. That is worth saying clearly. The seventy percent claim does not match this data.", 'card', card=C(t='facts', title='WHAT THE FLORIDA DATA SAYS', rows=[['Most', 'Winners did NOT go bankrupt'], ['~2,000', 'Linked to a bankruptcy within 5 years'], ['70%', 'Not supported by this data']]), au={'tension': .7, 'pops': 1})
V("But the researchers asked a sharper question. What happens when people who are already in financial trouble win a large prize?", 'home', 'dim', (960, 560, 1.0, 1.15, 0, 0), [PX(960, 1000, 1.0, 'sit', 0, 'sad', v=1)], au={'tension': .7, 'mystery': .6})
V("They compared winners of fifty to one hundred and fifty thousand dollars with winners of small prizes. The bigger winners were less likely to go bankrupt right away.", 'card', card=C(t='flow', title='THE $50K–$150K WINNERS', nodes=['Mid-size prize', 'Less likely to file at first', '3–5 years later...', '50% MORE likely to file'], endRed=1, note='Compared with small winners · Vanderbilt University'), au={'tension': .8, 'pops': 1})
V("But three to five years later, they were fifty percent more likely to file for bankruptcy.", 'card', card=C(t='bignum', v=50, cur='', label='MORE LIKELY TO FILE · 3–5 YEARS LATER', sub='Mid-size winners vs small winners · Hankins, Hoekstra & Skiba', fmt='raw', suf='%'), au={'tension': .9, 'hit': .8})
V("The paper's conclusion was blunt. Such cash windfalls only postpone bankruptcy rather than prevent it.", 'card', card=C(t='quote', q='...such transfers only postpone bankruptcy rather than prevent it.', who='— Review of Economics and Statistics, 2011'), au={'tension': .8, 'hit': .7})
V("Co-author Paige Skiba said it this way.", 'tvstudio', 'dim', (960, 540, 1.0, 1.1, 0, 0), au={'mystery': .6})
V("Winning the lottery seemed to do little to help lottery winners ease their debt.", 'card', card=C(t='quote', q='Winning the lottery seemed to do little to help lottery winners ease their debt.', who='— Paige Marta Skiba, Vanderbilt Law School, 2009'), au={'tension': .8, 'hit': .6})
V("Now compare that with Sweden. A separate study followed more than three thousand Swedish winners, five to twenty-two years after they won. Prizes ran from one hundred thousand to two million dollars.", 'card', card=C(t='facts', title='SWEDISH LOTTERY WINNERS · NBER STUDY', rows=[['3,000+', 'Winners followed, 5–22 years later'], ['$100K–$2M', 'Prize sizes'], ['Slowly', 'How they spent the money']]), au={'tension': .6, 'pops': 1})
V("They did not burn through the money fast. They spent it slowly over many years. Most kept working. And a decade later, big winners were still wealthier than small winners. They also reported more satisfaction with their lives, though not necessarily more happiness day to day.", 'skyline', 'day', (960, 700, 1.0, 1.1, 0, 0), au={'warm': .5, 'mystery': .4})
V("So who is right? Both. Most winners are fine. But some, especially those already in debt, can lose even a large prize. And the Swedish researchers said they did not know what happens with a jackpot far bigger than two million dollars.", 'card', card=C(t='compare', title='WHAT WE KNOW', a=['SWEDISH TOP PRIZE', 2e6], b=['WHITTAKER', 1.134e8], cur='$', note='Whittaker: cash after tax · Big Think on the NBER study; WV Encyclopedia'), au={'tension': .8, 'hit': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 5 — HOW A WINDFALL DISAPPEARS =================
CH(5, 'HOW A WINDFALL DISAPPEARS')
V("So why does money sometimes vanish? Nobody can say for sure. But the researchers pointed to some clues.", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .8})
V("Skiba said the results fit with some winners using their prize to take additional risks, or to buy expensive luxury goods.", 'card', card=C(t='quote', q='...some winners using their prize to take additional risks or buy expensive luxury goods.', who='— Paige Marta Skiba, 2009'), au={'tension': .7, 'hit': .6})
V("In the Florida study, mid-size winners did not use the money to pay off their debt, or to build up new assets.", 'home', 'dim', (960, 560, 1.0, 1.15, 0, 0), [PX(960, 1000, 1.0, 'sit', 0, 'sad', v=2)], au={'tension': .6, 'sad': .4})
V("Here is a simple example. Say a winner starts spending an extra ten thousand dollars a month. One million dollars would last one hundred months. That is about eight years.", 'card', card=C(t='bignum', v=8, cur='', label='$1M AT AN EXTRA $10K A MONTH', sub='Hypothetical example · simple arithmetic, not a statistic', fmt='raw', suf=' YEARS'), au={'tension': .7, 'hit': .6})
V("There is a simple way to think about it. A windfall is not an income. It is one bucket of money, once.", 'bakery', 'day', (960, 560, 1.0, 1.15, 0, 0), au={'mystery': .6, 'warm': .3})
V("If your spending rises as if the bucket refilled every month, the bucket runs dry. This is an illustration, not a statistic.", 'card', card=C(t='flow', title='HOW A WINDFALL CAN DISAPPEAR · ILLUSTRATION', nodes=['One big win', 'Gifts, debts, new habits', 'Spending rises every month', 'The bucket runs dry'], endRed=1, note='Illustration only, not data'), au={'tension': .8, 'pops': 1})
V("And in Whittaker's case, there was another gap. The headline number was three hundred and fourteen million. The cash after tax was about a third of that.", 'card', card=C(t='compare', title='HEADLINE VS CASH AFTER TAX', a=['JACKPOT', 3.149e8], b=['CASH AFTER TAX', 1.134e8], cur='$', note='West Virginia Encyclopedia'), au={'tension': .7, 'hit': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 6 — WHERE THINGS STAND =================
CH(6, 'WHERE THINGS STAND')
V("So where does the story stand at the start of December 2026?", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .8})
V("Whittaker's name is still the one people use when they warn about lottery money. But the research says the picture is more complicated than one man's story.", 'skyline', 'dim', (960, 700, 1.0, 1.1, 0, 0), au={'mystery': .6})
V("Jack Whittaker moved to Virginia. According to reports, he died on the twenty-seventh of June, 2020, at the age of seventy-two, after a long illness.", 'card', card=C(t='timeline', title='JACK WHITTAKER', items=[['2002', 'Wins $314.9M Powerball'], ['2007', '"I wish I\'d torn that ticket up"'], ['2018', 'NEFE: 70% claim not backed'], ['2020', 'Dies aged 72']], hi=3), au={'tension': .5, 'sad': .6})
V("And the seventy percent claim? NEFE's statement is still online in 2026. It has still never been backed up.", 'tvstudio', 'day', (960, 540, 1.0, 1.1, 0, 0), au={'mystery': .6})

# ================= LESSONS / OUTRO =================
V("So what can an ordinary person learn from a story about winning the lottery?", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .8})
V("Lesson one. Pay your debts and get advice before you give or spend. In the Florida study, mid-size winners did not pay off their debt.", 'card', card=F3('3 LESSONS FROM THE LOTTERY CURSE', [['1', 'Clear debt and get advice first']]), au={'warm': .6, 'pops': 1})
V("Lesson two. A windfall is not an income. Decide how long it has to last, and spend it as if it will not come again.", 'card', card=F3('3 LESSONS FROM THE LOTTERY CURSE', [['1', 'Clear debt and get advice first'], ['2', 'A windfall is not an income']]), au={'warm': .6, 'pops': 1})
V("And lesson three. Check the number before you repeat it. The famous seventy percent was never proven. The real story is more careful, and more useful.", 'card', card=F3('3 LESSONS FROM THE LOTTERY CURSE', [['1', 'Clear debt and get advice first'], ['2', 'A windfall is not an income'], ['3', 'Check the number before you repeat it']]), au={'warm': .6, 'pops': 1})
V("The truth about lottery winners is not a curse. It is a plan, or the lack of one.", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .7, 'warm': .3})
V("Most winners are fine. But money does not fix a plan that was not there before.", 'vault', 'dim', (300, 460, 1.0, 1.5, 0, 0), au={'mystery': .9, 'sad': .5}, gap=.8)
V("If you enjoyed this story, subscribe to Dray x finance for more stories about money and the people who lose it. And tell me in the comments: if you won a hundred million dollars tomorrow, what is the first thing you would do?", 'skyline', 'night', (960, 700, 1.0, 1.1, 0, 0), au={'warm': .6, 'endtail5': 1}, gap=1.2)
CARD(C(t='sources', lines=['ABC News, "Powerball Winner Says He\'s Cursed", 2007', 'West Virginia Encyclopedia; Wikipedia (pointer)', 'NEFE, "Research Statistic on Financial Windfalls", 2018', 'Vanderbilt University, 2009; Review of Economics and Statistics, 2011', 'NBER study via Big Think and The Motley Fool']), 4.0, {'warm': .4})
