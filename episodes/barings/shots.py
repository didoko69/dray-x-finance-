# Dray x finance — "One Trader Secretly Destroyed a 233-Year-Old Bank" (Barings)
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
LEESON = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=3, **k)
BANKER = lambda x, y=1000, s=1, p='stand', f=0, e='fear', v=0, **k: SU(x, y, s, p, f, e, v=v, **k)
JUDGE = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: SU(x, y, s, p, f, e, v=2, **k)
TRADERS = [BANKER(500 + i * 220, 1000, .85, 'stand', i % 2, 'fear', v=i % 5) for i in range(5)]
F3 = lambda title, rows: C(t='facts', title=title, rows=rows)

# ================= COLD OPEN =================
V("In February 1995, one trader in Singapore lost eight hundred and twenty-seven million pounds. And a bank that had survived for two hundred and thirty-three years was finished.", 'card', card=C(t='bignum', v=8.27e8, cur='£', label='LOST BY ONE TRADER · FEBRUARY 1995', sub='Barings Bank, founded 1762 · UK Parliament, 1995'), au={'tension': .8, 'hit': .8}, gap=.1)
V("How can one trader destroy a bank? And how did nobody inside it see it coming?", 'tradefloor', 'red', (960, 520, 1.0, 1.2, 0, 0, 3), TRADERS, fx=['redtick'], au={'tension': .9, 'alarm': .4})
V("His name was Nick Leeson. He was twenty-eight years old. And his losses were hidden in an account with a strange name: eight, eight, eight, eight, eight.", 'tradefloor', 'dim', fc_=fc(LEESON(960, 1000, 1.0, 'stand', 0, 'det'), 2.2, 2.5), hl='NICK LEESON · BARINGS', au={'mystery': .9, 'tension': .6})
V("Three questions. Who was Nick Leeson? Why did nobody stop him? And who paid?", 'card', card=F3('3 QUESTIONS', [['1', 'Who was Nick Leeson?'], ['2', 'Why did nobody stop him?'], ['3', 'Who paid for it?']]), au={'tension': .7, 'pops': 1})
V("His losses were more than twice the capital of the whole Barings group, which was about three hundred and fifty million pounds.", 'card', card=C(t='compare', title='BARINGS GROUP CAPITAL VS LOSSES', a=['CAPITAL · ABOUT', 3.5e8], b=['LOSSES', 8.27e8], cur='£', note='Bank of England board figures, via Reserve Bank of Australia'), au={'tension': .8, 'hit': .7})
V("Leeson pleaded guilty and went to prison. This is the story of Barings.", 'prison', 'dim', fc_=fc(LEESON(960, 1000, 1.0, 'stand', 0, 'sad'), 2.2), au={'mystery': .8, 'tension': .5, 'drop_after': 1}, gap=.7)
CARD(C(t='title', a='BARINGS'), 2.0, {'hit': 1, 'drop': 1})

# ================= CHAPTER 1 — THE OLDEST BANK IN BRITAIN =================
CH(1, 'THE OLDEST BANK IN BRITAIN')
V("Barings was founded in London in 1762 by Francis Baring. By 1995 it was the oldest merchant bank in Britain.", 'bankext', 'day', (960, 560, 1.1, 1.25, 0, 0), au={'warm': .5, 'mystery': .4})
V("A merchant bank advises companies and governments, and also trades in markets with its own money.", 'boardroom', 'day', (960, 520, 1.0, 1.15, 0, 0), [BANKER(500, 1000, .95, 'sit', 0, 'soft', v=1), BANKER(1420, 1000, .95, 'sit', 1, 'det', v=2)], au={'warm': .4})
V("It employed about four thousand people. Some of the press even called it the Queen's bank.", 'card', card=F3('BARINGS IN 1994', [['1762', 'Founded by Francis Baring'], ['~4,000', 'Employees'], ['Oldest', 'Merchant bank in Britain']]), au={'warm': .5, 'pops': 1})
V("Now meet Nick Leeson. He joined Barings in London in 1989, in settlements. That is the department that checks that trades were actually completed.", 'office', 'day', (960, 600, 1.0, 1.15, 0, 0), [LEESON(960, 1000, 1.0, 'stand', 0, 'soft')], au={'mystery': .6})
V("In 1992 he was sent to Singapore. There, he passed the exam to trade futures. A future is simply a bet on where a price will be on a future date.", 'tradefloor', 'day', (960, 520, 1.0, 1.15, 0, 0), fx=['greentick'], au={'cityamb': .4, 'tension': .4})
V("The exchange was called SIMEX. And Leeson's specialty was Japan's stock index, the Nikkei 225.", 'wallst', 'day', (960, 650, 1.0, 1.15, 0, -40), au={'tension': .5, 'mystery': .4})
V("At first, it looked like a triumph. Several accounts say he made around ten million pounds in a single year. About a tenth of the bank's profit.", 'card', card=C(t='bignum', v=1e7, cur='£', label='LEESON\'S REPORTED PROFIT · ONE YEAR · ABOUT', sub='Roughly 10% of Barings\' profit, per several accounts'), au={'warm': .5, 'hit': .6})
V("In June 1993, London promoted him to general manager in Singapore. It put him in charge of both sides of the desk.", 'boardroom', 'day', (960, 520, 1.0, 1.15, 0, 0), [LEESON(500, 1000, .95, 'sit', 0, 'soft'), BANKER(1420, 1000, .95, 'sit', 1, 'det', v=1)], au={'mystery': .8, 'tension': .5, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 2 — ACCOUNT 88888 =================
CH(2, 'ACCOUNT 88888')
V("On the third of July, 1992, the Singapore office opened a new account. Its number was eight, eight, eight, eight, eight.", 'card', card=C(t='bignum', v=88888, cur='', label='ACCOUNT NUMBER · OPENED 3 JULY 1992', sub='Barings Futures Singapore', fmt='raw'), au={'mystery': .8, 'hit': .6})
V("Its purpose was ordinary. It was meant to hold errors made by inexperienced traders, so mistakes would not spoil the main books.", 'desk', 'dim', (700, 540, 1.1, 1.3, 0, 0), au={'mystery': .7, 'tension': .4})
V("But an error account has a weakness. Nobody expects to find a fortune in it. So nobody looks very hard.", 'office', 'dim', fc_=fc(LEESON(960, 1000, 1.0, 'stand', 0, 'det'), 2.3, 2.6), au={'tension': .7, 'mystery': .6})
V("Leeson began to hide his losses there. The Bank of England's board later called it a complex and systematic process of deception and false reporting.", 'card', card=C(t='quote', q='A complex and systematic process of deception and false reporting.', who='— Board of Banking Supervision, via UK Chancellor, 1995'), au={'tension': .8, 'hit': .6})
V("And here is the flaw. As general manager, Leeson ran the trading desk. And he also ran the back office, the people who check and record the trades.", 'card', card=C(t='flow', title='THE FLAW', nodes=['Leeson makes the trades', 'Leeson records the trades', 'Leeson reports the results', 'Nobody checks'], endRed=1), au={'tension': .9, 'pops': 1})
V("It is like a cashier who also audits the till. If he takes money, who would ever know?", 'home', 'day', (960, 560, 1.0, 1.15, 0, 0), au={'mystery': .6, 'tension': .5})
V("The hidden losses grew fast. More than twenty million pounds by the end of 1993. More than two hundred million by the end of 1994.", 'card', card=C(t='chart', title='LOSSES HIDDEN IN ACCOUNT 88888', pts=[['END 1993', 2e7], ['END 1994', 2e8], ['FEB 1995', 8.27e8]], color='down', cur='£', note='"More than" £20m and £200m; £827m at collapse · UK Parliament'), au={'tension': .9, 'hit': .7})
V("Every bad trade needed cash to cover it. And that cash came from one place: London.", 'bankext', 'dim', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .8, 'tick': .5})
V("The board found that the money was advanced to Singapore with no independent check on the validity of the requests.", 'card', card=C(t='quote', q='...advanced to Singapore with no independent check on the validity of the requests.', who='— Chancellor Kenneth Clarke on the Board report, 1995'), au={'tension': .8, 'hit': .5})
V("Just before the collapse, the funding sent to Singapore was twice the capital of the entire group.", 'card', card=C(t='bignum', v=2, cur='', label='FUNDING SENT TO SINGAPORE VS GROUP CAPITAL', sub='Reserve Bank of Australia, summarising the Board report', fmt='raw', suf='×'), au={'tension': .9, 'hit': .8})
V("Imagine you are a manager in London. Every week Singapore asks for more money. Every week there is a reason. And every week, you send it.", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), [BANKER(960, 1000, 1.0, 'stand', 0, 'fear', v=1)], au={'mystery': .7, 'tension': .6, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 3 — THE WARNINGS =================
CH(3, 'THE WARNINGS')
V("Barings did not lack warnings. In 1994, its derivatives business looked wildly successful. Draft accounts showed a pre-tax profit of one hundred and two million pounds.", 'card', card=C(t='bignum', v=1.02e8, cur='£', label='BARINGS 1994 DRAFT PRE-TAX PROFIT', sub='Reserve Bank of Australia, summarising the Board report'), au={'warm': .5, 'hit': .6})
V("More than sixty percent of the revenue of its worldwide derivatives business came from Leeson's trading.", 'card', card=C(t='bignum', v=60, cur='', label='SHARE OF DERIVATIVES REVENUE FROM LEESON · OVER', sub='Reserve Bank of Australia', fmt='raw', suf='%'), au={'tension': .7, 'hit': .6})
V("The board later said such extraordinary profitability should have attracted close and thorough attention from management.", 'boardroom', 'day', (960, 520, 1.0, 1.15, 0, 0), [BANKER(500, 1000, .95, 'sit', 0, 'soft', v=1), BANKER(1420, 1000, .95, 'sit', 1, 'soft', v=3)], au={'tension': .6, 'mystery': .5})
V("It did not get it. The real picture was very different. Losses of about one hundred and eighty-five million pounds in 1994 had not been recognised.", 'card', card=C(t='compare', title='1994: WHAT LONDON SAW VS WHAT WAS REAL', a=['DRAFT PROFIT', 1.02e8], b=['UNRECOGNISED LOSSES', 1.85e8], cur='£', note='Reserve Bank of Australia, summarising the Board report'), au={'tension': .9, 'hit': .8})
V("In August 1994, internal auditors reviewed the Singapore operation. They recommended that Leeson should not control both the front and back office.", 'office', 'dim', (960, 600, 1.0, 1.15, 0, 0), [WK(700, 1000, .95, 'stand', 0, 'det', v=1)], au={'tension': .7, 'mystery': .6})
V("Barings failed to act on that recommendation.", 'card', card=C(t='headline', paper='THE DAILY LEDGER', date='AUGUST 1994', h='AUDITORS: SPLIT LEESON\'S ROLES', sub='Recommendation was not implemented, the Board later found'), au={'tension': .8, 'hit': .6})
V("The reason was confusion. Barings used a matrix system, where people reported in several directions. And no one carried ultimate responsibility for monitoring Leeson.", 'card', card=C(t='flow', title='WHO WAS RESPONSIBLE?', nodes=['London desk', 'Singapore office', 'Regional heads', 'Nobody in charge'], endRed=1), au={'tension': .8, 'pops': 1})
V("The Chancellor later put it bluntly: no one in Barings accepted responsibility for Leeson's activities for the whole of 1994.", 'court', 'dim', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .7, 'mystery': .5})
V("Then, in January 1995, the Singapore exchange itself raised a flag. It alerted Barings to Leeson's very large positions in Nikkei contracts. Senior management reportedly gave assurances.", 'wallst', 'dim', (960, 650, 1.0, 1.15, 0, -40), au={'tension': .8, 'tick': .5})
V("Leeson was now carrying a gigantic bet. One that only worked if Japan's stock market stayed calm. And on the seventeenth of January, the ground began to shake.", 'tradefloor', 'dim', fc_=fc(LEESON(960, 1000, 1.0, 'stand', 0, 'fear'), 2.2, 2.5), au={'tension': .9, 'riser': .5, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 4 — KOBE =================
CH(4, 'THE EARTHQUAKE')
V("On the seventeenth of January, 1995, a major earthquake struck the Japanese city of Kobe. The Nikkei fell sharply.", 'skyline', 'night', (960, 800, 1.3, 1.5, 0, 0), au={'tension': .9, 'mystery': .6})
V("Leeson had bet that the Nikkei would stay steady. Reports say he kept raising his bets that it would stay above nineteen thousand.", 'card', card=C(t='compare', title='THE NIKKEI 225', a=['LEESON\'S BET · STAY ABOVE', 19000], b=['23 JAN 1995', 17785], fmt='raw', note='Britannica; Singapore National Library Board'), au={'tension': .9, 'hit': .7})
V("Instead, it fell. By the twenty-third of January, the index was down to seventeen thousand seven hundred and eighty-five.", 'tradefloor', 'red', (960, 520, 1.0, 1.2, 0, 0, 3), TRADERS, fx=['redtick'], au={'tension': 1, 'alarm': .5})
V("Each fall meant more margin calls. A margin call is a demand to put up more cash to cover a losing bet. Barings could not keep up.", 'card', card=C(t='flow', title='THE TRAP', nodes=['Market falls', 'Losing bet grows', 'Margin call: more cash', 'Doubling down'], endRed=1), au={'tension': .9, 'pops': 1})
V("So Leeson did what many losing gamblers do. He doubled down, hoping the market would turn.", 'desk', 'dim', (700, 540, 1.1, 1.3, 0, 0), au={'tension': .9, 'tick': .6})
V("It did not. On the twenty-third of February, the Nikkei hit seventeen thousand five hundred and eighty.", 'card', card=C(t='bignum', v=17580, cur='', label='NIKKEI 225 · 23 FEBRUARY 1995', sub='Singapore National Library Board', fmt='raw'), au={'tension': 1, 'hit': .8})
V("That night, Leeson and his wife left Singapore for Kuala Lumpur. He was gone.", 'home', 'night', (960, 560, 1.0, 1.15, 0, 0), au={'mystery': .9, 'tension': .8})
V("Over the weekend, the Bank of England and the government took part in attempts to find a rescue. Nothing could be agreed.", 'bankext', 'night', (960, 560, 1.1, 1.25, 0, 0), au={'tension': .9, 'mystery': .6})
V("The Chancellor later said the government was not panicked into using public money to bail out the bank.", 'court', 'dim', (960, 560, 1.0, 1.15, 0, 0), au={'tension': .7})
V("On the twenty-sixth of February, 1995, Barings went into administration. A bank that had survived for two hundred and thirty-three years was over.", 'card', card=C(t='bignum', v=233, cur='', label='YEARS OLD · BARINGS WENT INTO ADMINISTRATION 26 FEB 1995', sub='Founded 1762', fmt='raw', suf=' YEARS'), au={'tension': 1, 'hit': 1})
V("The final bill was eight hundred and twenty-seven million pounds. Counting the cost of closing the positions, nine hundred and twenty-seven million.", 'card', card=C(t='compare', title='THE FINAL BILL', a=['LOSSES', 8.27e8], b=['WITH CLOSING COSTS', 9.27e8], cur='£', note='Reserve Bank of Australia, summarising the Board report'), au={'tension': .9, 'hit': .8, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 5 — THE FALL OF THE MAN =================
CH(5, 'THE MANHUNT')
V("Leeson did not stay in Kuala Lumpur. He went on to Sabah, then on the first of March he flew toward Europe through Brunei, Bangkok and Abu Dhabi.", 'skyline', 'night', (960, 700, 1.0, 1.1, 0, 0), au={'mystery': .8, 'tension': .6})
V("On the second of March, he was detained at Frankfurt airport.", 'bankext', 'dim', (960, 560, 1.0, 1.15, 0, 0), [LEESON(960, 1000, 1.0, 'stand', 0, 'sad')], au={'tension': .8, 'hit': .5})
V("In late November he was returned to Singapore. On the first of December, 1995, he pleaded guilty to two charges of fraud and forgery.", 'court', 'day', fc_=fc(LEESON(960, 1000, 1.0, 'stand', 0, 'sad'), 2.2, 2.5), au={'tension': .8})
V("He was sentenced to six and a half years in Changi prison. He was released in July 1999.", 'card', card=C(t='bignum', v=6.5, cur='', label="NICK LEESON'S SENTENCE · DECEMBER 1995", sub='Released July 1999', fmt='raw', suf=' YEARS'), au={'tension': .9, 'hit': .8})
V("Meanwhile, the bank had been sold to the Dutch group ING for one pound. ING also put in about five hundred and forty million pounds to pay Barings' creditors.", 'card', card=C(t='facts', title='THE END OF BARINGS', rows=[['£1', 'Price paid by ING'], ['£540M', 'Put in to pay creditors'], ['4,000', 'Employees, most unconnected to Singapore']]), au={'tension': .7, 'pops': 1})
V("Those four thousand employees had mostly nothing to do with Singapore. Their bank was gone almost overnight.", 'office', 'dim', (960, 600, 1.0, 1.15, 0, 0), [WK(700, 1000, .95, 'stand', 0, 'sad', v=1), WK(1220, 1000, .95, 'stand', 1, 'sad', v=2)], au={'sad': .8, 'tension': .4}, gap=.6)
V("In July 1995, the Board of Banking Supervision published its report. Its verdict was a virtual total failure of risk management systems and controls, and managerial confusion.", 'card', card=C(t='quote', q='Virtual total failure of risk management systems and controls, and managerial confusion.', who='— Board of Banking Supervision, July 1995'), au={'tension': .8, 'hit': .6})
V("The report said the failings were not about complexity. They were, in the board's words, primarily a failure by a number of individuals to do their jobs properly.", 'boardroom', 'dim', (960, 520, 1.0, 1.12, 0, 0), [BANKER(500, 1000, .95, 'sit', 0, 'fear', v=1), BANKER(1420, 1000, .95, 'sit', 1, 'fear', v=3)], au={'tension': .7, 'mystery': .5})
V("Christopher Sharples, then chairman of Britain's Securities and Futures Authority, summed it up this way.", 'tvstudio', 'dim', (960, 540, 1.0, 1.1, 0, 0), au={'mystery': .6})
V("Nick Leeson pulled the trigger, but Barings gave him the gun, the ammunition, and then more ammunition.", 'card', card=C(t='quote', q='Nick Leeson pulled the trigger, but Barings gave him the gun, the ammunition – and then more ammunition.', who='— Christopher Sharples, then chairman of the SFA'), au={'tension': .8, 'hit': .7})
V("Leeson declined to co-operate with the board's inquiry, and his solicitors disputed its conclusions. He had pleaded guilty to fraud and forgery.", 'prison', 'dim', (960, 560, 1.0, 1.12, 0, 0), au={'sad': .6, 'tension': .5, 'drop_after': 1}, gap=.9)

# ================= CHAPTER 6 — WHERE THINGS STAND =================
CH(6, 'WHERE THINGS STAND')
V("So where does everyone stand at the start of December 2026?", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .8})
V("Barings no longer exists as a bank. Its asset management arm lives on as part of the American insurer MassMutual.", 'bankext', 'day', (960, 560, 1.2, 1.0, 0, 0), au={'mystery': .6, 'warm': .3})
V("Leeson wrote a memoir, Rogue Trader, in 1996, and it was made into a film in 1999.", 'tvstudio', 'day', (960, 540, 1.0, 1.1, 0, 0), au={'warm': .4})
V("According to a report in City AM in February 2026, he now lives in Galway, Ireland, where he investigates corporate fraud.", 'card', card=C(t='timeline', title='NICK LEESON', items=[['1995', 'Barings collapses'], ['1995', 'Pleads guilty, 6.5 years'], ['1996', 'Publishes Rogue Trader'], ['1999', 'Released'], ['2026', 'Lives in Galway, fraud investigator']], hi=4), au={'tension': .5, 'mystery': .5})

# ================= LESSONS / OUTRO =================
V("So what can an ordinary person learn from a bank that lost more than twice its capital to one trader?", 'office', 'night', (960, 600, 1.0, 1.15, 0, 0), au={'mystery': .8})
V("Lesson one. Never let the person who makes the decisions be the only one who checks the results. That goes for a company, and for your own money.", 'card', card=F3('3 LESSONS FROM BARINGS', [['1', 'Nobody should mark their own homework']]), au={'warm': .6, 'pops': 1})
V("Lesson two. Extraordinary returns deserve questions. If something looks too good, ask where the money is really coming from.", 'card', card=F3('3 LESSONS FROM BARINGS', [['1', 'Nobody should mark their own homework'], ['2', 'Amazing profits need questions']]), au={'warm': .6, 'pops': 1})
V("And lesson three. Hidden losses never stay small. Doubling down to avoid admitting a mistake is how a small loss becomes a catastrophe.", 'card', card=F3('3 LESSONS FROM BARINGS', [['1', 'Nobody should mark their own homework'], ['2', 'Amazing profits need questions'], ['3', 'Admit small losses early']]), au={'warm': .6, 'pops': 1})
V("One trader lost eight hundred and twenty-seven million pounds. And the bank never asked the questions that mattered.", 'vault', 'dim', (300, 460, 1.0, 1.5, 0, 0), au={'mystery': .9, 'sad': .5}, gap=.8)
V("If you enjoyed this story, subscribe to Dray x finance for more stories about money, power and the people who lose it. And tell me in the comments: who was more to blame, Leeson, or the bank that never checked?", 'skyline', 'night', (960, 700, 1.0, 1.1, 0, 0), au={'warm': .6, 'endtail5': 1}, gap=1.2)
CARD(C(t='sources', lines=['UK Parliament (Hansard), Chancellor statement, 18 July 1995', 'Reserve Bank of Australia Bulletin, November 1995', 'Britannica; Singapore National Library Board', 'MoneyWeek; FIA MarketVoice; City AM, 2026', 'Wikipedia (pointer)']), 4.0, {'warm': .4})
CARD(C(t='blackend'), 1.5, {'silence': 1})
