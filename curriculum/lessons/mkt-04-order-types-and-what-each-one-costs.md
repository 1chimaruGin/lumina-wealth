---
id: mkt-04
title: Order types and what each one costs
track: markets
track_name: Markets & Trading
scope: Market, limit, stop. Each trades certainty of execution against certainty of
  price.
key_idea: Market orders guarantee execution but pay the full spread; limit orders
  guarantee price but might not execute; stops trigger market orders when price moves
  against you.
hard_truth: Market makers profit from the bid-ask spread you pay on every market order.
  Stop orders protect nothing in crashes—they execute at whatever price exists, often
  worse than your trigger. Small positions lose meaningful percentages to spreads.
check: On your brokerage platform, look up any stock you recognize. Note the bid price
  (what you'd receive if you sold now) and the ask price (what you'd pay to buy now).
  The difference in yen is the spread. Multiply by your position size to find the
  total cost of a market order.
relevance: Order types determine your hidden costs per trade; spreads consume significant
  percentages of small positions, a core constraint for capital-limited traders.
written_by: claude-code
---

# Order types and what each one costs

When you place an order, you're choosing between execution certainty and price certainty—you cannot have both.

A market order guarantees execution. You buy or sell immediately at the current market price. The cost: you always pay the full bid-ask spread, which is the gap between what buyers will pay and what sellers demand. On a typical liquid stock listed on the Tokyo Stock Exchange, this spread might be ¥1–¥3 per 100-share unit. On a 100-unit position, that's ¥100–¥300 in immediate losses just from the spread. You own the shares or cash instantly, but the price you get is the worst one currently available.

A limit order guarantees price but not execution. You specify a price and wait. If the stock moves away from your limit price, your order sits unfilled. You avoid paying the spread, but you might avoid execution entirely. This is structurally similar to posting a sign offering to buy milk at ¥150 when the store is selling it at ¥200—you're not going home with milk. The edge is worthless if you never execute.

A stop order (or stop-loss order) sets a trigger: when the price drops to your level, a market order is automatically placed. The intention is to limit losses. The reality: when a stop is triggered, the price is already moving against you. If a stock crashes overnight, your stop at ¥1,000 may execute at ¥950 or ¥800 because the market has gapped. During March 2020, many traders discovered that stops do not protect you in crashes—they execute you into them at terrible prices.

On each trade, you lose to the spread. On short-term trading, these losses compound. A trader making ten roundtrip trades faces 20 spread-crossing events. Even at ¥50 per event on a small position, that's ¥1,000 in costs before any actual losses or wins. Most retail traders only notice the fees charged by their broker, not the spreads they hand to the market-maker on the other side.

**Key idea.** Market orders guarantee execution but pay the full spread; limit orders guarantee price but might not execute; stops trigger market orders when price moves against you.

**Hard truth.** Market makers profit from the bid-ask spread you pay on every market order. Stop orders protect nothing in crashes—they execute at whatever price exists, often worse than your trigger. Small positions lose meaningful percentages to spreads.

**Check it yourself:** On your brokerage platform, look up any stock you recognize. Note the bid price (what you'd receive if you sold now) and the ask price (what you'd pay to buy now). The difference in yen is the spread. Multiply by your position size to find the total cost of a market order.
