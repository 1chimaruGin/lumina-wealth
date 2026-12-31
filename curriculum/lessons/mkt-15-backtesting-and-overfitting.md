---
id: mkt-15
title: Backtesting and overfitting
track: markets
track_name: Markets & Trading
scope: Any strategy can be made profitable on past data. The number of parameters
  is the tell.
key_idea: A rule that fits past prices well may only have fitted the noise. The more
  settings you tune, the less the past result proves.
hard_truth: Published backtests are the survivors of a long search. McLean and Pontiff
  (2016) found that stock anomalies from academic papers earned about 58% less after
  publication. Sellers of backtested tools profit from the sale, not the trades.
check: Compute 1 minus 0.95 to the power of 40. This is the chance that at least one
  of 40 rules with no real edge passes a 5% test by luck alone.
relevance: Pitches for backtested FX robots or trading courses in Japan show only
  the best past results. Ask how many versions were tested first.
written_by: claude-code
---

# Backtesting and overfitting

A backtest runs a trading rule on old prices. It asks one question: what would this rule have made?

The trap is search. You do not test one rule. You test many. You change the moving average length, the stop-loss level, the entry day. Then you keep the best result.

Here is a simple example with round numbers. Suppose you test 40 rules on 5 years of prices. None has any real edge. Each rule still has a 5% chance of passing a normal test of significance, which is a test of whether a result is probably not luck. So you expect about 2 rules to pass. Pick the best one and it looks like a winner.

The best-fit rule usually fails on new data. It learned the noise in the old prices. Its good results were partly luck in the selection. This is overfitting: the rule fits the past, not the future.

Count the parameters. A rule with two numbers has a small space to search. A rule with ten tunable settings can fit almost any history. The more knobs you turn, the more the result describes the knobs, not the market.

Good practice is to split the data in two. Build the rule on the first part. Test it once on the second part, called out-of-sample because the rule never saw it. If you looked at that part more than once, it is no longer untouched.

Even then, one good test is weak evidence. Ask how many rules were tried in total, including the ones quietly dropped. Ask whether trading costs were included. Many backtests ignore spreads (the gap between buy and sell prices), fees and slippage (the price moving against you before your order fills). Ignoring them makes every rule look better.

**Key idea.** A rule that fits past prices well may only have fitted the noise. The more settings you tune, the less the past result proves.

**Hard truth.** Published backtests are the survivors of a long search. McLean and Pontiff (2016) found that stock anomalies from academic papers earned about 58% less after publication. Sellers of backtested tools profit from the sale, not the trades.

**Check it yourself:** Compute 1 minus 0.95 to the power of 40. This is the chance that at least one of 40 rules with no real edge passes a 5% test by luck alone.
