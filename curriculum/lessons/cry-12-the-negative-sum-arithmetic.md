---
id: cry-12
title: The negative-sum arithmetic
track: crypto
track_name: Crypto
scope: Fees, spreads and MEV leave the participant pool. Before any price move, the
  aggregate is negative.
key_idea: Trading is a transfer between counterparties, so before any price move,
  the traders as a group lose exactly the fees and spreads they pay.
hard_truth: Every trade pays the spread and fees, so activity guarantees the aggregate
  loss, and your edge must clear that hurdle each time. Chague et al. (2019) found
  about 97% of persistent Brazilian day traders lost money.
check: Pick an exchange licensed in Japan as a crypto-asset exchange service provider
  (FSA register). From its published fee schedule, find the maker and taker fee for
  spot BTC and the buy-sell price gap shown in the app, then compute how far the price
  must rise for a buy-then-sell of ¥100,000 to break ev…
relevance: With zero spare capital, every round trip is a fixed percentage cost you
  must fund from income, so the spread matters more than any price forecast.
written_by: claude-code
---

# The negative-sum arithmetic

A crypto trade pays three intermediaries before the price moves in your favour. The exchange charges a fee: on spot order books, takers commonly pay roughly 0.1% to 0.6%, and simplified 'buy' buttons usually bake in more. The market maker keeps the bid-ask spread, a few basis points on large pairs and several percent on small coins. On Ethereum, bots can reorder transactions around yours, buying just before and selling just after, which Daian et al. (2019) named MEV. Flashbots' trackers log its cumulative total in the hundreds of millions of dollars, approximately.

Now the arithmetic. Bitcoin pays no coupon or dividend, so trading gains are just price moves between counterparties: one trader's gain is another's loss, before costs. Subtract the fees and spreads and the traders as a group are negative by exactly what they paid. Buy and sell with a 1% total spread and a 0.5% fee per side and you have lost about 2% of notional before the asset has moved. Recovering that requires a price rise of roughly 2% on top of whatever the market does.

Who collects? Exchanges and market makers earn on volume whichever way prices go, so their income does not depend on a forecast. Retail traders tend to trade hardest during news and sharp moves, exactly when spreads widen and better-informed flow is heaviest. Volume figures also mislead: Cong, Li, Tang and Yang (2023) estimate roughly 70% of reported volume on unregulated exchanges was wash trading. Headline volume is not evidence of liquidity you can trade into.

The mechanism is simple. Price is a transfer between participants, and every transfer pays a toll. The pool of traders starts behind by the total cost of every round trip, before anyone is right or wrong about direction.

**Key idea.** Trading is a transfer between counterparties, so before any price move, the traders as a group lose exactly the fees and spreads they pay.

**Hard truth.** Every trade pays the spread and fees, so activity guarantees the aggregate loss, and your edge must clear that hurdle each time. Chague et al. (2019) found about 97% of persistent Brazilian day traders lost money.

**Check it yourself:** Pick an exchange licensed in Japan as a crypto-asset exchange service provider (FSA register). From its published fee schedule, find the maker and taker fee for spot BTC and the buy-sell price gap shown in the app, then compute how far the price must rise for a buy-then-sell of ¥100,000 to break ev…
