---
id: mkt-07
title: 'Expectancy: edge times frequency minus costs'
track: markets
track_name: Markets & Trading
scope: The formula that decides whether a strategy makes money. Most 'edges' are negative
  after costs.
key_idea: A strategy makes money only if its average net return per trade, after all
  costs, times trade count is positive; frequency amplifies the sign.
hard_truth: 'Without an informational or cost advantage, the expected net result of
  retail trading is negative. The apparent edge is usually a measurement error: unrecorded
  costs and remembered wins. Most people trading this way lose money, and you are
  unlikely to be the exception.'
check: Look up the current bid and ask for a Japanese stock you would consider trading,
  and the commission schedule of a broker you could use. Compute the round-trip cost
  (spread plus a buy and a sell commission) as a percentage of a 500,000 JPY position.
relevance: Any short-term trading you do costs you evenings and spread on every trade,
  so judge it by net expectancy after costs, not by how often you win.
written_by: claude-code
---

# Expectancy: edge times frequency minus costs

Expectancy per trade = (win rate × average win) − (loss rate × average loss) − round-trip cost. Multiply by the number of trades in the period. Frequency does not create an edge. It multiplies whatever the sign already is.

Hypothetical example: a strategy wins 45% of the time, averaging +2.0%, and loses 55% of the time, averaging −1.5%. Gross expectancy: (0.45 × 2.0) − (0.55 × 1.5) = 0.90 − 0.825 = +0.075% per trade. That looks like a small edge. Now charge a round-trip cost of 0.20% for the bid-ask spread crossed twice, slippage and fees. Net expectancy: −0.125% per trade. At 200 trades a year, that is about −25% of capital before compounding. The strategy only works on paper that ignores costs.

Notice the proportions. The gross edge was 0.075%, and costs were 0.20%, almost three times larger. Costs are charged on every trade whether it wins or loses, so a high-frequency approach pays its toll more often.

Who is on the other side? Usually market makers and institutions that see more order flow, pay tighter spreads and execute faster. Your strategy has to beat their costs and information, not just the gross number.

The base rates are unkind. Barber and Odean (2000) studied US discount-brokerage households from 1991 to 1996. The most active traders earned about 11.4% a year, against 17.9% for the market. A 2019 study of Brazilian day traders by Chague and colleagues found that roughly 97% of those who kept trading for more than 300 days lost money.

Most people never measure the inputs: win rate, payoff size and cost. They remember the winners.

**Key idea.** A strategy makes money only if its average net return per trade, after all costs, times trade count is positive; frequency amplifies the sign.

**Hard truth.** Without an informational or cost advantage, the expected net result of retail trading is negative. The apparent edge is usually a measurement error: unrecorded costs and remembered wins. Most people trading this way lose money, and you are unlikely to be the exception.

**Check it yourself:** Look up the current bid and ask for a Japanese stock you would consider trading, and the commission schedule of a broker you could use. Compute the round-trip cost (spread plus a buy and a sell commission) as a percentage of a 500,000 JPY position.
