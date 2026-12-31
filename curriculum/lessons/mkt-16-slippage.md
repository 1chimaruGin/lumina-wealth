---
id: mkt-16
title: Slippage
track: markets
track_name: Markets & Trading
scope: The gap between the backtest price and the price you got.
key_idea: A backtest price is not your fill price. The spread, your own order's impact
  and delay all cost money, so test with realistic fills.
hard_truth: Your counterparties are often professionals with faster systems who earn
  the spread. Studies find costs often consume much of the gross return of frequent
  strategies; check current research for magnitudes. Backtests almost always flatter
  results.
check: Open the quote page for any Tokyo-listed stock on your broker or the JPX site
  during trading hours. Note the bid and ask, and whether the quote is real-time or
  delayed. Compute (ask minus bid) divided by the mid price, as a percent. That gap
  is your round-trip cost before fees.
relevance: If you test trading ideas in code, model the spread and fills. Otherwise
  your backtest may show profit that no real brokerage account would earn.
written_by: claude-code
---

# Slippage

A backtest tests a trading rule on old prices. It asks: if I had followed this rule, what would I have made? Most backtests assume you trade at one clean price, such as the closing price.

Real trades do not work like that. Every stock has two prices at once. The bid is the highest price a buyer will pay. The ask is the lowest price a seller will take. The gap between them is the spread.

If you buy at market, you pay the ask. If you sell at market, you get the bid. A round trip, buying and then selling, costs you the whole spread. Backtests often count this cost as zero.

Worked example. A stock has bid 1,000 yen and ask 1,002 yen. The backtest assumes a fill at 1,001 yen. Your real buy fills at 1,002 yen. Your real sell fills at 1,000 yen. The round trip costs 2 yen, which is 0.2% of 1,000 yen.

Your rule made 0.15% per trade before costs. After the spread, it loses 0.05% per trade. Trade often, and that loss repeats every time.

Two more costs add to this. Market impact: a large order pushes the price against you. Delay: the price can move in the seconds between your signal and your fill. Fast traders can profit from prices that are slightly out of date. This is called adverse selection.

Slippage is the name for all of this. It is the gap between the price you expected and the price you got. Fees are separate and come on top.

A limit order sets your own price. It can avoid the spread, but it may never fill. Then you miss the trades that moved away from you, and the backtest does not show those misses either.

**Key idea.** A backtest price is not your fill price. The spread, your own order's impact and delay all cost money, so test with realistic fills.

**Hard truth.** Your counterparties are often professionals with faster systems who earn the spread. Studies find costs often consume much of the gross return of frequent strategies; check current research for magnitudes. Backtests almost always flatter results.

**Check it yourself:** Open the quote page for any Tokyo-listed stock on your broker or the JPX site during trading hours. Note the bid and ask, and whether the quote is real-time or delayed. Compute (ask minus bid) divided by the mid price, as a percent. That gap is your round-trip cost before fees.
