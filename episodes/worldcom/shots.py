# Dray x finance — "The $11 Billion Fraud Hidden in Plain Sight (WorldCom)"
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
EBB = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=1, **k)     # Ebbers
SULL = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=0, **k)    # Sullivan
COOP = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=4, **k)    # Cooper
AUD = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='det', v=0, **k: WK(x, y, s, p, f, e, v=v, **k)
SAVER = lambda x=960, y=1000, s=1.3, p='stand', f=0, e='soft', **k: PX(x, y, s, p, f, e, v=1, **k)
F = lambda title, rows: C(t='facts', title=title, rows=rows)
FL = lambda title, nodes, **k: C(t='flow', title=title, nodes=nodes, **k)
def one(a, z=1.3, z1=1.48): return dict(cam=(a['x'], 760, z, z1, 0, 0), actors=[a])
def SC(text, env, light, a, au=None, z=1.3, z1=1.48, **kw):
    o = one(a, z, z1); V(text, env, light, o['cam'], o['actors'], au=au, **kw)
def face(a, env='office', light='dim', z=2.2): return CUT(env, light, fc_=fc(a, z))
def two(env, light, acts, z=1.1, z1=1.25, y=700): return CUT(env, light, (960, y, z, z1, 0, 0), acts)

# ================= COLD OPEN =================
SC("Eleven billion dollars of false accounting, sitting inside one of America's biggest phone companies.", 'office', 'day', AUD(960, p='hold', e='fear'), au={'tension': .9, 'hit': 1}, hl='$11 BILLION OF FAKE NUMBERS', z=1.75, z1=2.0,
   cuts=[CUT('card', card=F('WORLDCOM', [['$11B', 'False accounting'], ['2002', 'It all came out']]))])
SC("A few of its own auditors were hunting it. At night. In secret.", 'office', 'dim', COOP(960, p='hold'), au={'tension': .8, 'mystery': .8, 'tick': .6}, z=1.7, z1=1.9,
   cuts=[face(COOP(960, e='fear'), 'office', 'dim')])
SC("So how did WorldCom hide an eleven billion dollar fraud in plain sight?", 'office', 'day', EBB(960, e='det'), au={'tension': .9, 'mystery': .7, 'hit': .5}, z=1.7, z1=1.95,
   cuts=[CUT('desk', 'day', (700, 560, 1.2, 1.4, 0, 0))])
V("Who ordered it? Why did the outside auditors miss it? And who paid the price?", 'card', card=F('3 QUESTIONS', [['1', 'Who ordered it?'], ['2', 'How did the auditors miss it?'], ['3', 'Who paid the price?']]), au={'mystery': .8, 'pops': 1}, gap=.6)
CARD(C(t='title', a='HIDDEN IN PLAIN SIGHT'), 1.8, {'hit': 1, 'drop': 1})

# ================= CHAPTER 1 — THE MILKMAN'S EMPIRE =================
CH(1, 'THE DEAL MACHINE')
SC("The man at the top was Bernard Ebbers. Before telecoms, he had been a milkman, a bouncer, a basketball coach and a motel owner.", 'office', 'day', EBB(960, e='soft'), au={'warm': .6}, hl='BERNARD EBBERS · CEO',
   cuts=[CUT('card', card=F('BEFORE TELECOMS', [['Milkman', 'and bouncer'], ['Coach', 'Basketball'], ['Motels', 'His first business']]))])
V("In nineteen eighty-three, a small long distance company called L D D S was born in Mississippi. By nineteen eighty-five, Ebbers was running it.", 'card', card=C(t='timeline', title='THE START', items=[['1983', 'LDDS born'], ['1985', 'Ebbers is CEO'], ['1995', 'WorldCom']], hi=1), au={'warm': .5, 'pops': 1})
SC("The name said what it did. Long Distance Discount Services. Cheaper long distance calls.", 'office', 'day', AUD(960, p='point', e='soft', v=1), au={'warm': .5})
SC("Then came the real engine. Buying other companies. One after another, bigger and bigger.", 'boardroom', 'day', EBB(960, p='point'), au={'warm': .5, 'tension': .3},
   cuts=[face(EBB(960), 'boardroom', 'day')])
V("Each deal made the company bigger. A bigger company meant a higher share price. And a higher share price paid for the next deal.", 'card', card=FL('THE DEAL MACHINE', ['Buy a company', 'Get bigger', 'Share price up', 'Buy again']), au={'warm': .6, 'pops': 1})
SC("In nineteen ninety-seven, WorldCom stunned the industry. It announced a deal for M C I, a company far more famous than itself.", 'tvstudio', 'dim', AUD(600, p='point', e='soft', v=2), au={'warm': .5, 'hit': .5})
V("The price was thirty-seven billion dollars.", 'card', card=C(t='bignum', v=3.7e10, cur='$', label='THE MCI DEAL · ANNOUNCED 1997', sub='One of the biggest mergers of its time'), au={'hit': .8, 'warm': .5})
SC("Wall Street loved it. In nineteen ninety-nine, the shares traded above sixty-four dollars.", 'tradefloor', 'day', AUD(960, p='lookup', e='soft'), au={'warm': .6, 'crowdpanic': 0}, fx=['greentick'])
SC("Ebbers was not done. WorldCom agreed to buy Sprint, in a deal of about one hundred and fifteen billion dollars.", 'boardroom', 'day', EBB(960, e='soft'), au={'warm': .4, 'tension': .4})
SC("But regulators in America and Europe objected. In two thousand, the deal was called off.", 'court', 'dim', EBB(960, e='sad'), au={'tension': .7, 'hit': .7})
SC("The deal machine had stopped. And a company built to grow by buying now had to grow by itself.", 'wallst', 'dim', EBB(960, e='fear'), au={'mystery': .8, 'tension': .6})
SC("At the same time, the telecom boom was turning. Too many companies had built too many networks. Prices were falling.", 'skyline', 'dim', AUD(960, e='sad', v=2), au={'tension': .7, 'mystery': .5})
SC("So the numbers should have turned ugly. On paper, they did not. And that is where the second story begins.", 'office', 'dim', SULL(960, e='soft'), au={'mystery': 1, 'tension': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 2 — THE NUMBER THAT NEVER MOVED =================
CH(2, 'THE 42% ILLUSION')
SC("WorldCom's biggest expense had a plain name. Line costs.", 'desk', 'day', AUD(1500, p='point', v=1), au={'mystery': .6})
V("These were the fees it paid other phone companies to carry its calls over their wires. Every single quarter, the bill had to be paid.", 'card', card=FL('WHAT ARE LINE COSTS?', ['A customer calls', "Uses others' lines", 'WorldCom pays a fee']), au={'warm': .4, 'pops': 1})
SC("Investors watched one ratio closely. How much of every dollar of revenue was eaten by line costs.", 'tradefloor', 'day', AUD(960, p='lookup'), au={'mystery': .6})
V("WorldCom kept reporting about forty-two percent. Quarter after quarter. A later investigation found the real figure typically ran above fifty.", 'card', card=C(t='compare', title='LINE COSTS AS A SHARE OF REVENUE', a=['REPORTED', 42], b=['REALITY (OVER)', 50], fmt='raw', unit='%', note="Special committee of WorldCom's board, 2003"), au={'tension': .9, 'hit': .8})
SC("In charge of the numbers was the finance chief, Scott Sullivan.", 'office', 'day', SULL(960, e='soft'), au={'mystery': .7}, hl='SCOTT SULLIVAN · CFO')
SC("According to the board's investigation, the first trick used reserves. Money set aside to pay expected bills.", 'vault', 'dim', SULL(1100, f=1), au={'mystery': .7, 'tension': .5})
V("When those reserves were released without good reason, costs looked smaller and profits looked bigger. In nineteen ninety-nine and two thousand, that was worth about three point three billion dollars.", 'card', card=C(t='bignum', v=3.3e9, cur='$', label='RESERVE RELEASES · 1999–2000', sub='Used to shrink reported line costs'), au={'tension': .8, 'hit': .7})
SC("But a reserve is like a jar of coins. Sooner or later, it runs empty.", 'home', 'dim', SULL(960, e='fear'), au={'mystery': .8, 'tension': .6})
V("So in two thousand and one, a bolder method took over. Ordinary line costs were moved off the expense list, and recorded as assets.", 'card', card=FL('THE SECOND TRICK', ['Pay a line fee', "Call it an 'asset'", 'Cost vanishes', 'Profit appears'], endRed=1), au={'tension': .8, 'pops': 1})
SC("Here is the simple version. Imagine you pay your rent, then write in your records that you bought part of a house.", 'home', 'day', SAVER(960, p='hold', e='soft'), au={'warm': .5})
SC("Your money is gone either way. But on paper, you did not spend it. You invested it. And you look far richer than you are.", 'home', 'dim', SAVER(960, e='det'), au={'mystery': .7, 'tension': .5},
   cuts=[face(SAVER(960, e='fear'), 'home', 'dim')])
V("From early two thousand and one to early two thousand and two, about three point eight billion dollars of costs were handled this way.", 'card', card=C(t='bignum', v=3.8e9, cur='$', label='LINE COSTS RECORDED AS ASSETS', sub='First quarter 2001 to first quarter 2002'), au={'tension': .9, 'hit': .8})
SC("Look at just one quarter. The first three months of two thousand and two.", 'office', 'dim', AUD(960, p='hold', v=2), au={'mystery': .8, 'tick': .5})
V("WorldCom reported a profit before tax of two hundred and forty million dollars. The truth was a loss of five hundred and seventy-eight million.", 'card', card=F('FIRST QUARTER OF 2002', [['+$240M', 'Reported pre-tax profit'], ['−$578M', 'What it should have been']]), au={'tension': 1, 'hit': .9})
SC("Revenue was dressed up too. Inside the company there was a process called Close the Gap. It hunted for extra revenue to hit the growth Wall Street had been promised.", 'boardroom', 'dim', SULL(960, p='point'), au={'tension': .7, 'mystery': .5}, hl="'CLOSE THE GAP'")
SC("Some employees complained. A few refused to make entries. But according to the investigation, none took effective action until the spring of two thousand and two.", 'office', 'dim', AUD(960, e='fear', v=1), au={'mystery': .8, 'tension': .6})
SC("And the outside auditor, Arthur Andersen? The report called its audits inadequate. Andersen said key material had never been handed over to it.", 'bankext', 'dim', AUD(600, e='sad', v=2), au={'mystery': .7, 'tension': .5})
SC("The lie was sitting in the balance sheet, in plain sight. Someone just had to open the right drawer.", 'office', 'dim', COOP(960, p='stand'), au={'mystery': 1, 'tension': .7, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 3 — THE NIGHT AUDITORS =================
CH(3, 'THE NIGHT AUDITORS')
SC("That someone was Cynthia Cooper, the head of internal audit. Her job was to check the company from the inside.", 'office', 'day', COOP(960), au={'warm': .5, 'mystery': .5}, hl='CYNTHIA COOPER · INTERNAL AUDIT')
SC("According to Time magazine, in March two thousand and two, a worried executive brought her a problem. Four hundred million dollars had been taken out of a reserve in his division.", 'office', 'day', AUD(700, p='point', e='fear', v=2), au={'mystery': .8, 'tension': .5})
SC("Andersen reportedly said it was not a problem. Sullivan told her to back off.", 'boardroom', 'dim', SULL(960, p='point'), au={'tension': .8, 'hit': .6},
   cuts=[face(COOP(960, e='det'), 'boardroom', 'dim')])
SC("She did not back off.", 'office', 'dim', COOP(960), au={'tension': .7, 'drop_after': 1}, z=1.5, z1=1.75)
SC("Cooper and her group began digging. They worked late into the night and kept the project secret.", 'office', 'dim', AUD(960, p='hold', v=0), au={'mystery': 1, 'tick': .7})
SC("In late May, they found a gaping hole. Huge sums of everyday phone fees were sitting in the books as investments.", 'desk', 'dim', COOP(1500, p='point', e='fear'), au={'tension': .9, 'hit': .8}, hl='THE HOLE')
SC("On the eleventh of June, Sullivan gave her ten minutes. According to a company timeline, he then asked her to delay the audit.", 'office', 'dim', SULL(960, p='stand', e='soft'), au={'tension': .8, 'tick': .6})
SC("She said that would not happen.", 'office', 'dim', COOP(960), au={'tension': .7}, z=1.5, z1=1.75)
SC("The very next day, she took it to the head of the board's audit committee.", 'boardroom', 'day', COOP(960, p='point'), au={'tension': .6, 'riser': .5})
SC("Her team also confronted the controller, David Myers. According to an internal audit memo, he admitted he knew the accounting could not be justified.", 'office', 'dim', SU(960, 1000, 1.3, 'stand', 0, 'sad', v=3), au={'tension': .8, 'mystery': .5}, hl='DAVID MYERS · CONTROLLER')
V("On the twentieth of June, the audit committee heard the case. Four days later, Sullivan and Myers were told to resign or be fired.", 'card', card=C(t='timeline', title='JUNE 2002', items=[['JUN 11', 'Asked to delay the audit'], ['JUN 12', 'Audit committee told'], ['JUN 20', 'Committee hears it'], ['JUN 24', 'Resign or be fired'], ['JUN 25', 'Public told']], hi=3), au={'tension': .8, 'pops': 1})
SC("Myers resigned. Sullivan refused, and was fired.", 'boardroom', 'red', SULL(960, e='sad'), au={'tension': .9, 'hit': .8})
SC("Ebbers was already gone. He had resigned in April, as the share price sank and questions piled up about money the company had lent him.", 'office', 'dim', EBB(960, e='sad'), au={'mystery': .7, 'tension': .5})
V("The board had approved loans so he would not have to sell his shares when the price fell. By the time he left, they added up to about four hundred and eight million dollars.", 'card', card=C(t='bignum', v=4.08e8, cur='$', label='COMPANY LOANS TO ITS OWN CEO', sub='So he would not have to sell shares'), au={'tension': .9, 'hit': .7})
SC("Then came the twenty-fifth of June. And the company finally told the public.", 'tvstudio', 'dim', AUD(600, p='point', e='fear', v=2), au={'tension': .9, 'riser': .8, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 4 — THE COLLAPSE =================
CH(4, 'THE COLLAPSE')
V("WorldCom said it had overstated a key measure of earnings by more than three point eight billion dollars.", 'card', card=C(t='headline', paper='THE DAILY LEDGER', date='JUNE 2002', h='WORLDCOM ADMITS $3.8 BILLION HOLE', sub='Finance chief fired'), au={'hit': 1, 'tension': .8})
SC("The next day, the Securities and Exchange Commission took the company to court.", 'court', 'day', AUD(960, p='point', v=1), au={'tension': .7, 'hit': .5})
SC("Shares that had once traded above sixty-four dollars were now worth only pennies.", 'tradefloor', 'red', SAVER(960, p='lookup', e='fear'), au={'tension': 1, 'crowdpanic': .3}, fx=['redtick'],
   cuts=[CUT('card', card=C(t='compare', title='ONE SHARE OF WORLDCOM', a=['1999 PEAK', 64.5], b=['AFTER THE NEWS', .2], cur='$', note='About 20 cents on 25 June 2002 (AP timeline)'))])
SC("Imagine a worker who kept their retirement savings in that stock, because it was a giant and it felt safe.", 'home', 'dim', SAVER(960, p='sit', e='sad'), au={'sad': .8, 'mystery': .4})
SC("Jobs went too. Seventeen thousand cuts had been announced that very month, even before the news broke.", 'skyline', 'dim', AUD(960, p='walk', e='sad', v=0, mv=160), au={'sad': .7})
V("On the twenty-first of July, WorldCom filed for bankruptcy. It listed about one hundred and seven billion dollars in assets.", 'card', card=C(t='bignum', v=1.07e11, cur='$', label='ASSETS LISTED · 21 JULY 2002', sub='Largest US bankruptcy in history at that time'), au={'tension': 1, 'hit': 1})
V("It was the biggest bankruptcy America had ever seen, far larger than Enron's, only months before.", 'card', card=C(t='compare', title='ASSETS AT BANKRUPTCY', a=['ENRON · 2001', 63400000000], b=['WORLDCOM · 2002', 107000000000], cur='$', note='Source: CNN/Money, July 2002'), au={'tension': .9, 'hit': .7})
SC("And the hole kept growing. By November, it was about nine billion dollars. Eventually, the figure widely reported was about eleven billion.", 'office', 'dim', AUD(960, p='hold', e='fear', v=2), au={'tension': .9, 'mystery': .6})
V("Three point eight. Then nine. Then eleven.", 'card', card=C(t='chart', title='THE FRAUD AS IT GREW', pts=[['JUNE 2002', 3.8], ['NOV 2002', 9], ['LATER', 11]], color='down', fmt='raw', unit='B', labels=True, note='US dollars, approximate'), au={'tension': 1, 'hit': .8})
SC("Washington moved fast. Just five weeks after the first announcement, on the thirtieth of July, the President signed the Sarbanes-Oxley Act.", 'court', 'day', AUD(960, p='point', v=1), au={'warm': .4, 'tension': .4})
SC("Among other things, it made chief executives and finance chiefs personally certify their company's accounts.", 'boardroom', 'day', SU(960, 1000, 1.3, 'hold', 0, 'det', v=2), au={'warm': .5})
SC("At the end of that year, Time named Cynthia Cooper one of its Persons of the Year, alongside two other women who had sounded alarms.", 'tvstudio', 'dim', COOP(600, e='soft'), au={'warm': .7})
SC("But the people at the top still had to face a judge. And Ebbers said he had done nothing wrong.", 'court', 'dim', EBB(960), au={'mystery': .9, 'tension': .6, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 5 — WHO PAID =================
CH(5, 'WHO PAID')
SC("Before a committee of Congress, Ebbers declined to answer questions, using his constitutional right to stay silent. At his church, he said no one would find that he had knowingly committed fraud.", 'court', 'day', EBB(960, e='sad'), au={'mystery': .7, 'tension': .5})
SC("His defense was clear. Sullivan ran the fraud, and kept his boss in the dark.", 'court', 'dim', EBB(960, p='point'), au={'tension': .6})
SC("Sullivan pleaded guilty and testified against him. He told the jury Ebbers had said the company had to hit its numbers.", 'court', 'day', SULL(960, e='sad'), au={'tension': .8},
   cuts=[CUT('card', card=C(t='quote', q='We have to hit our numbers.', who='— Ebbers, as Sullivan testified'))])
SC("The jury believed the prosecution. In March two thousand and five, Ebbers was convicted on all nine counts.", 'court', 'red', EBB(960, e='fear'), au={'tension': 1, 'hit': 1}, hl='GUILTY · 9 COUNTS')
V("The sentence was twenty-five years in prison. He appealed, and lost.", 'card', card=C(t='bignum', v=25, cur='', fmt='raw', suf=' YEARS', label="BERNARD EBBERS' SENTENCE · JULY 2005", sub='Conviction upheld on appeal in 2006'), au={'tension': .9, 'hit': .8})
SC("He entered prison in two thousand and six. In December two thousand and nineteen he was released early because of failing health. He died weeks later, aged seventy-eight.", 'prison', 'dim', EBB(960, p='sit', e='sad'), au={'sad': .8})
V("Sullivan, whom the judge called the architect of the fraud, got five years, after helping the government. Others in the accounting office were sentenced too.", 'card', card=F('OTHER SENTENCES', [['5 years', 'Scott Sullivan, CFO'], ['1 year + 1 day', 'David Myers and Buford Yates'], ['5 months', 'Betty Vinson, accountant'], ['Probation', 'Troy Normand, accountant']]), au={'mystery': .6, 'pops': 1})
SC("That last part matters. Some of these were accounting staff who made entries they were told to make. Following orders did not protect them.", 'office', 'dim', AUD(960, e='sad', v=1), au={'mystery': .8, 'tension': .4})
SC("Investors went to court as well. Settlements in the main class action topped six billion dollars.", 'court', 'day', SAVER(960, p='point', e='det'), au={'warm': .4, 'tension': .3})
V("The bank Citigroup alone agreed to pay two point six five billion dollars, while denying that it broke any law. That sounds large, but Time had put investor losses at more than one hundred and seventy-five billion.", 'card', card=C(t='compare', title='LOST vs RECOVERED', a=['LOSSES (TIME)', 175000000000], b=['SETTLEMENTS', 6100000000], cur='$', note='Share value lost vs class action settlements — rough scale'), au={'tension': .8, 'hit': .6})
SC("The company itself survived in a new form. It came out of bankruptcy in two thousand and four, using the name M C I.", 'bankext', 'day', AUD(600, p='walk', e='soft', v=0, mv=140), au={'warm': .5})
SC("In two thousand and six, M C I became part of Verizon. The WorldCom name was gone.", 'skyline', 'night', AUD(960, e='soft', v=2), au={'mystery': .6})

# ================= LESSONS / OUTRO =================
SC("So how did WorldCom hide it? Not in a secret vault. It hid ordinary bills in the one place that made them look like wealth.", 'office', 'dim', COOP(960), au={'mystery': .9})
V("Lesson one. When results stay smooth while the whole industry is struggling, ask how.", 'card', card=F('3 LESSONS FROM WORLDCOM', [['1', 'Too smooth? Ask how']]), au={'warm': .6, 'pops': 1})
V("Lesson two. Do not read profit alone. Check how much cash is left after all the spending, including what the company calls investment.", 'card', card=F('3 LESSONS FROM WORLDCOM', [['1', 'Too smooth? Ask how'], ['2', 'Check cash, not just profit']]), au={'warm': .6, 'pops': 1})
V("And lesson three. Never put your whole future into one company, even a giant, even the one that pays your salary.", 'card', card=F('3 LESSONS FROM WORLDCOM', [['1', 'Too smooth? Ask how'], ['2', 'Check cash, not just profit'], ['3', 'Never bet it all on one company']]), au={'warm': .6, 'pops': 1})
SC("Eleven billion dollars did not need a master of disguise. It needed people who did not ask, and it ended with one who did.", 'office', 'dim', COOP(960, e='soft'), au={'mystery': .9, 'sad': .5}, gap=.8)
SC("If you enjoyed this story, subscribe to Dray x finance for a new money story every day. And tell me in the comments: if your boss told you to change the numbers, what would you do?", 'skyline', 'night', AUD(960, p='lookup', e='soft', v=1), au={'warm': .6, 'endtail5': 1}, z=1.15, z1=1.3, gap=1.2)
CARD(C(t='sources', lines=["WorldCom board special committee report (SEC filing, 2003)", 'US Securities and Exchange Commission releases', 'TIME magazine, 2002; CNN/Money; PBS NewsHour', 'CNBC, NBC News, CBS News and AP', 'Wikipedia (background on Bernard Ebbers)']), 4.0, {'warm': .4})
CARD(C(t='blackend'), 1.5, {'silence': 1})

# ---------- extra camera angles so something changes every few seconds in the first 100 s ----------
def ADD(start, *cuts):
    d = next(s for s in S if (s.get('text') or '').startswith(start)); d['cuts'] = d.get('cuts', []) + list(cuts)
ADD('In nineteen eighty-three', CUT('skyline', 'day', (960, 760, 1.15, 1.35, 0, 0), [EBB(960, e='soft')]))
ADD('The name said', face(AUD(960, e='soft', v=1), 'office', 'day'))
ADD('Each deal made', CUT('boardroom', 'day', (960, 760, 1.3, 1.5, 0, 0), [EBB(960, p='point', e='soft')]))
ADD('In nineteen ninety-seven', face(EBB(960, e='soft'), 'tvstudio', 'dim'))
ADD('Wall Street loved it', face(EBB(960, e='soft'), 'tradefloor', 'day'))
ADD('Ebbers was not done', CUT('card', card=F('THE NEXT TARGET', [['Sprint', 'A rival phone company'], ['$115B', 'The agreed deal']])))
ADD('But regulators', face(EBB(960, e='fear'), 'court', 'dim'))
