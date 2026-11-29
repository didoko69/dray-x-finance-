# Sources — compound-interest (researched 2026-11-29)
1. McKinsey "Prime Numbers: Markets will be markets" (Aug 4, 2022; Gupta, Kohn, Koller, Rehm) https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/the-strategy-and-corporate-finance-blog/markets-will-be-markets-an-analysis-of-long-term-returns-from-the-s-and-p-500
   - S&P 500 mean total yearly return 1996–mid-June 2022: 9% nominal, 6.8% real. Since ~1800 stocks returned 6.5–7.0%/yr after inflation (Siegel, Stocks for the Long Run, 5th ed.).
   - S&P 500 declined in 2000, 2001, 2002; fell 37% in 2008; 22% in first half of 2022; declined only five times 1996–mid-2022.
2. Quote Investigator, "The Eighth Wonder of the World Is Compound Interest" https://quoteinvestigator.com/2019/09/09/interest/
   - No substantive evidence Einstein said it. Earliest close match: unsigned ad, Cleveland Plain Dealer, April 27, 1925 (Equity Savings & Loan). First Einstein attribution found: 1988 (A. Michael Lipper quoted in Courier-Post). "The Ultimate Quotable Einstein" (Princeton, 2010) lists it under "Probably Not By Einstein".
3. CFPB "How does compound interest work?" https://www.consumerfinance.gov/ask-cfpb/how-does-compound-interest-work-en-1683/ (reviewed Nov 20, 2026)
   - "Compound interest is when you earn interest on the money you've saved and on the interest you earn along the way." Example: $1,000 at 5% -> $1,050 -> $1,102.50.
4. IRS IR-2025-111 (Nov 13, 2025) https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500
   - 2026 401(k) employee deferral limit $24,500; 2026 IRA limit $7,500.
5. investor.gov compound interest glossary pages — fetched, but body text did not extract; NOT used for any claim.

## Own calculations (python, reproducible)
Assumptions: $200 contributed at the end of every month, 7% a year compounded monthly (i.e. 0.5833%/month), balance at age 65. 7% chosen because it is close to the long-run inflation-adjusted stock return (6.8% / 6.5–7%), so results approximate today's money. Hypothetical, not a forecast.
- Emma: $200/mo ages 20–30 (120 months, $24,000 paid in) -> $34,617 at 30 -> $398,308 at 65.
- Leo: $200/mo ages 30–65 (420 months, $84,000 paid in) -> $360,211 at 65.
- Both from 20 to 65 (540 months, $108,000 in) -> $758,519. Delay cost = 758,519 - 360,211 = $398,308 (52.5% of 758,519).
- Balances Emma/Leo: age 40 $69,568/$34,617; 50 $139,809/$104,185; 60 $280,968/$243,994; 65 $398,308/$360,211.
- Start at 31 (34 years): $333,615. Start at 25 (40 yrs): $524,963. At 0% return Emma has $24,000 and Leo $84,000.
- 10 years at 7% monthly compounding = x2.01.
