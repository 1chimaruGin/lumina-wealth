---
id: mkt-11
title: 'Options: what you are actually buying'
track: markets
track_name: Markets & Trading
scope: A right with an expiry. Time decay is the price of the optionality.
key_idea: An option is a priced right with a deadline; the buyer pays time decay to
  the seller for the chance of a large move.
hard_truth: Buyers need a large move before expiry; many short-dated options expire
  worthless (figures vary by study). Selling is the same bet from the other side,
  needing margin you cannot post. Without capital, it is a fast way to lose a fixed
  sum.
check: On a free public options chain for any listed stock or index, take the at-the-money
  call expiring in about 30 days and the one about 90 days out. Subtract intrinsic
  value from each premium to get time value. If implied volatility is similar across
  both, the 30-day time value should be about 0.58 ti…
relevance: For you, options are a pricing lesson, not an income route; reading free
  chains costs nothing, but Japanese tax treatment differs by product and venue, so
  confirm with NTA.
written_by: claude-code
---

# Options: what you are actually buying

An option is a contract that gives its buyer the right, not the obligation, to buy (a call) or sell (a put) an asset at a fixed strike price on or before an expiry date. The buyer pays a premium up front, and that premium is the buyer's maximum loss. The seller keeps the premium and takes on the obligation.

The premium has two parts. Intrinsic value is what the option would pay if exercised now: a call struck at 100 on a stock trading at 110 has 10 of it. Time value is the rest, the price of the chance that the stock moves further before expiry. Only time value decays, and that decay is what the seller collects.

Decay is not linear. For an at-the-money option, a common approximation is value ≈ 0.4 × price × volatility × √(years to expiry). Take a 100 stock with 30% annual volatility: one year gives about 12, three months about 6, one month about 3.5. Value falls fastest near expiry. The buyer pays this decay every day, whether or not the stock moves. The approximation holds only near the money; deep in or out of the money, behaviour differs.

Who is on the other side? Mostly market makers and institutions that sell options and hedge by trading the underlying. They collect a variance risk premium: on average, implied volatility (what options price in) has exceeded the volatility that subsequently occurs. Coval and Shumway (2001) found that at-the-money S&P 500 futures straddles, buying both a call and a put, lost money on average. The buyer must make the move exceed the premium and costs, before a deadline.

**Key idea.** An option is a priced right with a deadline; the buyer pays time decay to the seller for the chance of a large move.

**Hard truth.** Buyers need a large move before expiry; many short-dated options expire worthless (figures vary by study). Selling is the same bet from the other side, needing margin you cannot post. Without capital, it is a fast way to lose a fixed sum.

**Check it yourself:** On a free public options chain for any listed stock or index, take the at-the-money call expiring in about 30 days and the one about 90 days out. Subtract intrinsic value from each premium to get time value. If implied volatility is similar across both, the 30-day time value should be about 0.58 ti…
