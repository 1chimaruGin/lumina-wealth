---
id: mkt-13
title: Futures, contango and roll yield
track: markets
track_name: Markets & Trading
scope: Why a commodity ETF can fall while the commodity rises.
key_idea: A futures-based fund earns the commodity's price change plus or minus the
  roll gap. Check the curve before trusting the chart.
hard_truth: In contango, roll costs come out of your return every month, whatever
  the commodity does. The other side is hedgers and professional traders who price
  this gap daily. Mostly, a long-only commodity fund is a poor way to track its commodity.
check: Compute (100/103)^12 and confirm it is about 0.70. Then find the 'roll' or
  'index methodology' section in the prospectus of any US-listed commodity ETF and
  note which contract month it holds.
relevance: A commodity fund's chart may show a rising price while your return falls.
  Read the fund's roll method before comparing it to spot prices.
written_by: claude-code
---

# Futures, contango and roll yield

A futures contract is a deal to buy or sell a commodity at a fixed price on a fixed future date. Oil, natural gas, wheat and copper all trade this way. Most commodity ETFs do not hold barrels or bushels. They hold futures.

Futures expire. So the fund must sell the expiring contract and buy a later one. This is called rolling. The price gap between the two contracts decides whether each roll costs money or earns it.

When later contracts cost more, the curve is in contango. When they cost less, it is in backwardation. Contango is common when supply is plentiful and storage is cheap.

Worked example, round numbers. The fund sells its expiring contract at $100 and buys the next one at $103. That contract converges to the spot price, the price for immediate delivery, by its expiry. Spot stays at $100, so the contract falls back to $100. The fund loses $3 on $103, about 2.9%.

Repeat this each month with the gap intact. $100 becomes about $70 after 12 months, while the commodity itself did nothing. A rising spot price does not guarantee a gain for a fund that rolls.

Collateral interest, the return on the cash the fund holds against its contracts, offsets part of this. It does not remove it. In backwardation, rolling earns a gain instead.

Who is on the other side? Producers and users hedge by locking in prices with futures. Their demand shapes the curve. Long speculators tend to earn when the curve is backwardated, because hedgers pay them to take price risk.

The extremes can break any model. In April 2020 the front-month WTI oil contract settled at minus $37.63 per barrel. Funds holding it were badly hit.

**Key idea.** A futures-based fund earns the commodity's price change plus or minus the roll gap. Check the curve before trusting the chart.

**Hard truth.** In contango, roll costs come out of your return every month, whatever the commodity does. The other side is hedgers and professional traders who price this gap daily. Mostly, a long-only commodity fund is a poor way to track its commodity.

**Check it yourself:** Compute (100/103)^12 and confirm it is about 0.70. Then find the 'roll' or 'index methodology' section in the prospectus of any US-listed commodity ETF and note which contract month it holds.
