# Dray x finance — "Silicon Valley Bank Explained: The $42 Billion Bank Run"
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

BOARD = [SU(500, 1000, .95, 'sit', 0, 'det', v=1), SU(1420, 1000, .95, 'sit', 1, 'soft', v=2)]
BECKER = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=1, **k)
TEC = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: WK(x, y, s, p, f, e, v=2, **k)       # typical startup finance manager (illustrative)
CROWD = lambda: [PX(500 + i * 170, 1000, .8, 'run' if i % 2 else 'stand', i % 2, 'fear', v=i % 3) for i in range(6)]

# ================= COLD OPEN =================
V("Thursday, March the ninth, 2023. Santa Clara, California.", 'skyline', 'dim', (960, 700, 1.0, 1.15, 0, -60), au={'mystery': .7, 'tension': .5, 'cityamb': .4})
V("By the end of this single day, customers of Silicon Valley Bank will have pulled out forty-two billion dollars.", 'card', card=C(t='bignum', v=42e9, cur='$', label='WITHDRAWN IN ONE DAY · MARCH 9, 2023', sub='FDIC testimony to the U.S. Senate'), au={'tension': .8, 'hit': .7})
V("And the next morning, customers have lined up another one hundred billion dollars to go out the door.", 'card', card=C(t='compare', title='DEPOSITS LEAVING SVB', a=['MARCH 9 · LEFT', 42e9], b=['MARCH 10 · SCHEDULED', 100e9], cur='$', note='Fed Vice Chair Michael Barr, Senate testimony'), au={'tension': .9, 'hit': .8})
V("The bank cannot pay. Regulators shut it down on Friday morning, in the biggest U.S. bank failure since two thousand eight.", 'bankext', 'red', (960, 600, 1.1, 1.25, 0, 0, 3), CROWD(), fx=['crowdq'], au={'tension': 1, 'hit': .7, 'crowdpanic': .5})
V("How does a bank with two hundred and nine billion dollars in assets collapse in about two days?", 'tradefloor', 'red', (960, 520, 1.0, 1.15, 0, 0), fx=['redtick'], au={'tension': .9})
V("And did anyone see it coming?", 'office', 'night', fc_=fc(BECKER(960, 1000, 1.0, 'stand', 0, 'fear'), 2.3, 2.6), au={'mystery': 1, 'tension': .7, 'drop_after': 1}, gap=.9)
V("This is the story of Silicon Valley Bank.", 'skyline', 'night', (960, 800, 1.3, 1.5, 0, 0), au={'mystery': 1, 'tension': .7, 'drop_after': 1}, gap=1.0)
CARD(C(t='title', a='SILICON VALLEY BANK'), 2.0, {'hit': 1, 'drop': 1})

# ================= CHAPTER 1 — THE BOOM =================
CH(1, 'THE BOOM')
V("Silicon Valley Bank had one specialty. The technology industry.", 'bankext', 'day', (960, 600, 1.0, 1.15, 0, 0), au={'warm': .6, 'mystery': .3})
V("Start-ups kept their money there. So did the venture capital firms that funded them.", 'office', 'day', (960, 600, 1.05, 1.2, 0, 0), [TEC(700, 1000, .95, 'stand', 0, 'soft'), SU(1220, 1000, .95, 'stand', 1, 'soft', v=3)], au={'warm': .6, 'mystery': .3})
V("The bank was led by Greg Becker, its chief executive.", 'office', 'day', fc_=fc(BECKER(960, 1000, 1.0, 'stand', 0, 'soft'), 2.2), hl='GREG BECKER · SVB CEO', au={'warm': .5, 'mystery': .4})
V("As the tech industry boomed, the bank grew at breathtaking speed.", 'wallst', 'day', (960, 700, 1.1, 1.0, 0, 0), [SU(600 + i * 180, 1000, .85, 'stand', i % 2, 'soft', v=i) for i in range(4)], au={'warm': .8, 'crowd': .3})
V("According to the Federal Reserve's own review, its assets jumped from seventy-one billion dollars in 2019 to more than two hundred and eleven billion in 2021. The bank had tripled in size.", 'card', card=C(t='chart', title='SVB ASSETS ($)', pts=[['2019', 7.1e10], ['2021', 2.11e11]], color='up', cur='$', note='Federal Reserve review: "tripled in size"'), au={'warm': .7, 'pops': .6})
V("There was just one problem hiding inside that growth. Look at who owned the deposits.", 'office', 'dim', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .7, 'tension': .4})
V("In the United States, bank deposits are insured up to two hundred and fifty thousand dollars per account.", 'card', card=C(t='bignum', v=250000, cur='$', label='DEPOSIT INSURANCE LIMIT', sub='Per depositor, per insured bank'), au={'warm': .5, 'hit': .5})
V("But SVB's customers were mostly companies, holding far more than that. At the end of twenty twenty-two, eighty-eight percent of its deposits were uninsured.", 'card', card=C(t='facts', title='SVB DEPOSITS · END OF 2022', rows=[['88%', 'Uninsured deposits'], ['$191B', 'Total deposits'], ['$13.3B', 'Held by just the 10 largest accounts']]), au={'tension': .6, 'pops': 1})
V("Think about what that means. If your money is not insured, you have a reason to leave the moment you get nervous.", 'desk', 'dim', (700, 540, 1.1, 1.3, 0, 0), au={'mystery': .7, 'tension': .5})
V("And most of these customers worked in the same industry, read the same news and knew the same investors. If one got scared, many would.", 'boardroom', 'dim', (960, 520, 1.0, 1.15, 0, 0), BOARD, au={'mystery': .7, 'tension': .5, 'drop_after': 1}, gap=.8)

# ================= CHAPTER 2 — THE BET =================
CH(2, 'THE BET')
V("A bank does not just keep your money in a vault. It invests it, and it earns a profit on the difference.", 'vault', 'day', (960, 560, 1.0, 1.12, 0, 0), au={'warm': .5, 'mystery': .4})
V("SVB put a large part of its deposits into bonds. Bonds are usually seen as a safe, boring place for money.", 'tradefloor', 'day', (960, 520, 1.0, 1.15, 0, 0), au={'warm': .5, 'mystery': .4})
V("But bonds have a catch. When interest rates rise, older bonds that pay less become worth less.", 'card', card=C(t='flow', title='THE BOND CATCH', nodes=['Interest rates rise', 'Old bonds pay less than new ones', 'Old bonds lose market value', 'Selling early means a real loss'], endRed=1), au={'tension': .6, 'pops': 1})
V("In twenty twenty-two, the Federal Reserve raised rates quickly. And the Fed's review says SVB's unrealized losses on its securities rose rapidly.", 'tvstudio', 'dim', (960, 540, 1.0, 1.15, 0, 0), au={'tension': .7, 'mystery': .4})
V("An unrealized loss is a loss on paper. As long as the bank held those bonds and never had to sell them, the damage stayed hidden.", 'desk', 'dim', (960, 540, 1.1, 1.3, 0, 0), au={'mystery': .8, 'tension': .5})
V("But a bank that cannot sell its bonds is only safe if its depositors stay calm.", 'office', 'night', fc_=fc(BECKER(960, 1000, 1.0, 'stand', 0, 'det'), 2.3, 2.6), au={'mystery': .9, 'tension': .6, 'drop_after': 1}, gap=.7)
V("There were warnings. The Fed's review says supervisors began warning SVB's management about its risks in late 2021, more than a year before the failure.", 'boardroom', 'dim', (960, 520, 1.0, 1.12, 0, 0), BOARD, au={'tension': .7, 'mystery': .4})
V("In August 2022, the Fed rated the bank's governance and controls as deficient.", 'card', card=C(t='facts', title='WARNING SIGNS · FED REVIEW', rows=[['AUG 2022', 'Governance rated "Deficient-1"'], ['31', 'Open supervisory warnings at failure'], ['3x', 'About triple the number at peer banks']]), au={'tension': .8, 'hit': .6})
V("The review also found that the bank's pay structure did not include risk metrics. And it said the board put short-run profits above effective risk management.", 'card', card=C(t='quote', q='Put short-run profits above effective risk management.', who='— Federal Reserve review of SVB, April 2023, on the board'), au={'tension': .8, 'hit': .7})
V("The Fed did not escape blame either. Its supervision hours for the bank fell by more than forty percent between 2017 and 2020.", 'court', 'dim', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .7})
V("A senior Fed official would later call it a textbook case of bank mismanagement.", 'card', card=C(t='quote', q='A textbook case of bank mismanagement.', who='— Fed Vice Chair Michael Barr, March 28, 2023'), au={'tension': .8, 'hit': .8})
V("Still, in early March 2023, the bank had not collapsed yet. It was waiting for something to set it off.", 'skyline', 'night', (960, 800, 1.2, 1.4, 0, 0), au={'mystery': .9, 'tension': .7, 'drop_after': 1}, gap=.8)

# ================= CHAPTER 3 — THE SPARK =================
CH(3, 'THE SPARK')
V("On Wednesday, March the eighth, SVB told investors it had sold twenty-one billion dollars of securities.", 'tradefloor', 'dim', (960, 520, 1.0, 1.15, 0, 0), fx=['redtick'], au={'tension': .8, 'tick': .5})
V("The sale locked in a loss of one point eight billion dollars after tax. So the bank announced it needed to raise new money.", 'card', card=C(t='headline', paper='MARKET WATCH DAILY', date='MARCH 8, 2023', h='SVB SELLS $21 BILLION OF BONDS AT A LOSS, SEEKS NEW CAPITAL', sub='Share sale of $1.25 billion planned'), au={'tension': .9, 'hit': .7})
V("The plan was meant to shore up the bank. It did not calm anyone.", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), [BECKER(960, 1000, 1.0, 'stand', 0, 'fear')], au={'tension': .9})
V("Investors read the announcement as a warning. When markets opened on Thursday, SVB's stock fell by about thirty percent, and kept falling.", 'tradefloor', 'red', (960, 520, 1.1, 1.25, 0, 0, 2), fx=['redtick'], au={'tension': 1, 'hit': .6})
V("Here is an everyday way to picture what comes next. Imagine a party with a coat check. Everyone hands in a coat. The staff lends a few out, because they assume nobody will ask for all of them at once.", 'card', card=C(t='flow', title='A BANK RUN, EXPLAINED', nodes=['Everyone leaves a coat', 'Staff lend most of them out', 'Word spreads that coats are missing', 'Everyone asks at once'], endRed=1), au={'mystery': .6, 'pops': 1})
V("That is a bank run. Even a healthy bank cannot hand back everything on the same day. And SVB was not healthy.", 'vault', 'red', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .9})
V("Imagine the finance manager of a small start-up, with payroll due on Friday and the company's money sitting in SVB.", 'office', 'dim', fc_=fc(TEC(960, 1000, 1.0, 'stand', 0, 'fear'), 2.2), au={'sad': .5, 'tension': .8})
V("Do you wait and hope? Or do you move the money right now, before everyone else does?", 'office', 'red', fc_=fc(TEC(960, 1000, 1.0, 'stand', 0, 'fear'), 2.5, 2.8), au={'tension': 1, 'tick': .7})
V("Many customers made the same choice. The CEO held a call with venture investors, asking them to stay calm.", 'boardroom', 'red', (960, 520, 1.0, 1.15, 0, 0), BOARD, au={'tension': 1, 'tick': .6})
V("It did not work. By the end of the day, forty-two billion dollars had left the bank.", 'card', card=C(t='bignum', v=42e9, cur='$', label='DEPOSITS WITHDRAWN · THURSDAY', sub='FDIC and Fed: by the end of March 9'), au={'tension': 1, 'hit': 1})
V("The Fed's review puts that in perspective. Wachovia, another bank that suffered a run, lost about ten billion dollars over eight days.", 'card', card=C(t='compare', title='HOW FAST THE MONEY LEFT', a=['WACHOVIA · 8 DAYS', 10e9], b=['SVB · 1 DAY', 42e9], cur='$', note='Federal Reserve review'), au={'tension': 1, 'hit': .8})
V("That evening, SVB updated its bankers about the outflows. That effectively killed the share sale.", 'desk', 'night', (700, 540, 1.2, 1.4, 0, 0), au={'tension': .9, 'tick': .6})
V("And management told regulators to expect another one hundred billion dollars to leave in the morning.", 'office', 'red', (960, 400, 1.2, 1.4, 0, 0), au={'tension': 1, 'hit': .7, 'drop_after': 1}, gap=.8)

# ================= CHAPTER 4 — THE WEEKEND =================
CH(4, 'THE WEEKEND')
V("On Friday, March the tenth, California regulators closed the bank at its headquarters in Santa Clara. The FDIC took control.", 'bankext', 'dim', (960, 600, 1.0, 1.15, 0, 0), CROWD(), au={'tension': .9, 'hit': .6})
V("Later, a Fed official explained why. The bank could not meet its obligations to pay depositors that day.", 'court', 'dim', (960, 560, 1.0, 1.12, 0, 0), au={'tension': .8})
V("Customers faced a long weekend not knowing whether their company's money was gone.", 'bankext', 'night', (960, 700, 1.0, 1.15, 0, 0), [TEC(700, 1000, .9, 'stand', 0, 'fear'), PX(1200, 1000, .9, 'stand', 1, 'sad', v=2)], au={'sad': .7, 'tension': .6})
V("Regulators tried to find a buyer. Two early suitors, PNC and the Royal Bank of Canada, backed away. Bids were due Sunday, and there was no sale.", 'boardroom', 'dim', (960, 520, 1.0, 1.15, 0, 0), BOARD, au={'tension': .8, 'tick': .5})
V("On Sunday, March the twelfth, the government stepped in. It announced that all depositors at SVB would be protected, even the uninsured ones.", 'card', card=C(t='headline', paper='THE DAILY LEDGER', date='MARCH 12, 2023', h='U.S. TO PROTECT ALL SVB DEPOSITORS', sub='Management removed; investors not protected'), au={'tension': .8, 'hit': .8})
V("Another bank, Signature Bank in New York, was closed the same evening.", 'bankext', 'red', (960, 560, 1.2, 1.0, 0, 0), au={'tension': .9})
V("The cost of making depositors whole was first estimated at twenty billion dollars for SVB. By law, that cost is recovered through a special fee on other banks.", 'card', card=C(t='bignum', v=20e9, cur='$', label='ESTIMATED COST TO THE DEPOSIT INSURANCE FUND', sub='FDIC estimate, March 2023 · recovered through fees on banks'), au={'tension': .7, 'hit': .6})
V("On Monday, SVB reopened as a new bridge bank run by the FDIC. Its British arm was sold to HSBC for one pound.", 'bankext', 'day', (960, 600, 1.0, 1.15, 0, 0), au={'tension': .7})
V("But the fear had already spread. Shares of First Republic Bank plunged by about sixty percent that day.", 'tradefloor', 'red', (960, 520, 1.1, 1.25, 0, 0), fx=['redtick'], au={'tension': .9, 'hit': .6})
V("Within days, the Swiss bank Credit Suisse was borrowing up to fifty billion Swiss francs from its central bank. And eleven banks put thirty billion dollars into First Republic.", 'card', card=C(t='timeline', title='THE WEEK THE BANKING SYSTEM SHOOK', items=[['MAR 8', 'SVB announces bond sale and share plan'], ['MAR 9', '$42B withdrawn in a day'], ['MAR 10', 'SVB closed by regulators'], ['MAR 12', 'All depositors protected; Signature closed'], ['MAR 16', '11 banks put $30B into First Republic'], ['MAR 17', 'SVB parent files Chapter 11']], hi=1), au={'tension': .9, 'hit': .7})
V("On March the seventeenth, SVB's parent company, SVB Financial Group, filed for bankruptcy.", 'court', 'dim', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .8, 'hit': .6})
V("And by the end of the month, the FDIC had sold much of what was left to First Citizens Bank, about seventy-two billion dollars of assets at a sixteen point five billion dollar discount.", 'card', card=C(t='facts', title='THE SALE OF SVB', rows=[['$72B', 'Assets bought by First Citizens'], ['$16.5B', 'Discount'], ['$167B', 'Assets in the FDIC bridge bank']]), au={'tension': .6, 'pops': 1}, gap=.8)

# ================= CHAPTER 5 — WHO WAS TO BLAME =================
CH(5, 'WHO WAS TO BLAME')
V("Then came the question everyone asked. Who was to blame?", 'court', 'dim', (960, 560, 1.0, 1.12, 0, 0), au={'mystery': .8, 'tension': .5})
V("On April twenty-eighth, the Federal Reserve published its own review. It was unusually blunt. It said the bank's board and management failed to manage their risks.", 'card', card=C(t='headline', paper='MARKET WATCH DAILY', date='APRIL 28, 2023', h='FED REVIEW: SVB MANAGERS FAILED, AND SO DID SUPERVISORS', sub='Fed admits it did not act fast enough'), au={'tension': .8, 'hit': .7})
V("But it also said Fed supervisors did not fully appreciate the bank's vulnerabilities, and did not make sure they were fixed quickly enough.", 'boardroom', 'dim', (960, 520, 1.0, 1.15, 0, 0), BOARD, au={'tension': .7})
V("The story did not end there. In January 2025, the FDIC sued seventeen former SVB executives and directors, including the former chief executive.", 'card', card=C(t='headline', paper='THE DAILY LEDGER', date='JANUARY 2025', h='FDIC SUES 17 FORMER SVB LEADERS OVER FAILURE', sub='Gross negligence and breach of fiduciary duty alleged'), au={'tension': .9, 'hit': .8})
V("The FDIC alleges gross negligence and breaches of fiduciary duty. These are allegations, and the sources we reviewed show no ruling on their merits.", 'court', 'dim', fc_=fc(BECKER(960, 1000, 1.0, 'stand', 0, 'det'), 2.2), au={'tension': .7})
V("In October 2025, a federal judge ruled that the FDIC had sufficiently alleged its claims, so the case could go forward.", 'court', 'day', (960, 560, 1.1, 1.25, 0, 0), au={'tension': .7})
V("Separately, in August 2026, a federal judge ruled in a different case. The bank's former parent company could not pass a one point seven one billion dollar loss on to the FDIC.", 'card', card=C(t='bignum', v=1.71e9, cur='$', label='CLAIM BLOCKED BY A FEDERAL JUDGE', sub='August 2026 · SVB Financial Trust v. FDIC'), au={'tension': .8, 'hit': .6})
V("After a bench trial, the judge found that executives had been negligent in taking excessive interest rate and liquidity risk, with encouragement from the board.", 'court', 'dim', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .8})
V("And the parent company? Its bankruptcy plan took effect in November 2024. Its old shares were cancelled, and a liquidating trust took over what remained.", 'card', card=C(t='timeline', title='SVB FINANCIAL GROUP', items=[['MAR 17, 2023', 'Files Chapter 11'], ['AUG 2, 2024', 'Plan confirmed'], ['NOV 7, 2024', 'Plan takes effect; old shares cancelled']], hi=2), au={'sad': .6, 'hit': .5})
V("The government protected SVB's depositors. For shareholders, the loss was total.", 'bankext', 'dim', (960, 600, 1.0, 1.1, 0, 0), [PX(700, 1000, .9, 'stand', 0, 'sad', v=1), PX(1200, 1000, .9, 'stand', 1, 'sad', v=3)], au={'sad': .8, 'drop_after': 1}, gap=.9)

# ================= LESSONS / OUTRO =================
V("So how did a bank this big fail this fast?", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .8})
V("The answer is simple, and it is uncomfortable. Trust is the only thing a bank cannot hand back in one day.", 'wallst', 'dim', (960, 700, 1.1, 1.0, 0, 0), [SU(600 + i * 180, 1000, .85, 'stand', i % 2, 'soft', v=i) for i in range(4)], au={'mystery': .7})
V("Lesson one. Know the insurance limit. In the United States it is two hundred and fifty thousand dollars per depositor, per bank.", 'card', card=C(t='facts', title='3 LESSONS FROM SVB', rows=[['1', 'Know your $250,000 limit']]), au={'warm': .6, 'pops': 1})
V("Lesson two. Concentration is a risk. When everyone shares the same bank, the same industry and the same fear, they move together.", 'card', card=C(t='facts', title='3 LESSONS FROM SVB', rows=[['1', 'Know your $250,000 limit'], ['2', 'Same crowd = same fear']]), au={'warm': .6, 'pops': 1})
V("And lesson three. Safe-looking assets can still lose value. Ask what happens when interest rates change.", 'card', card=C(t='facts', title='3 LESSONS FROM SVB', rows=[['1', 'Know your $250,000 limit'], ['2', 'Same crowd = same fear'], ['3', 'Even bonds can lose value']]), au={'warm': .6, 'pops': 1})
V("Silicon Valley Bank did not fall because of one bad loan. It fell because of one bad week, and a crowd that moved faster than the bank could.", 'vault', 'dim', (300, 460, 1.0, 1.5, 0, 0), au={'mystery': .9, 'sad': .5}, gap=.8)
V("If you enjoyed this story, subscribe to Dray x finance for more stories about money, power and the people who lose it. And tell me in the comments: would you have pulled your money out on that Thursday?", 'skyline', 'night', (960, 700, 1.0, 1.1, 0, 0), au={'warm': .6, 'endtail5': 1}, gap=1.2)
CARD(C(t='sources', lines=['Federal Reserve: Review of the Supervision and Regulation of SVB, April 2023', 'FDIC Chairman Gruenberg, Senate Banking testimony, March 28, 2023', 'CNBC and NPR on Fed Vice Chair Barr\'s testimony; Axios and Reuters timelines', 'American Banker, Jan 2025; Bloomberg Law, Oct 2025; PYMNTS/Reuters, Aug 2026', 'SVB Financial Group Chapter 11 plan notice, Nov 7, 2024']), 4.0, {'warm': .4})
CARD(C(t='blackend'), 1.5, {'silence': 1})
