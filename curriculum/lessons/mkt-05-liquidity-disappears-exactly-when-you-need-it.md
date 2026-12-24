---
id: mkt-05
title: Liquidity disappears exactly when you need it
track: markets
track_name: Markets & Trading
scope: Depth is a fair-weather number. The exit is narrower than the entrance.
key_idea: 'Quoted depth is conditional: it vanishes when many holders want out at
  once, so size positions to the exit, not the entry.'
hard_truth: Your exit is priced by whoever is still quoting when you sell, which in
  stress is the fewest people. Retail sells at the bid, which in a crash can sit far
  below the last price shown. Without spare capital, a 10% gap can force a sale you
  did not plan.
check: Download daily closes for the Nikkei 225 for 2 August and 5 August 2024 from
  JPX or any public data source. Compute the one-day percentage change and confirm
  it matches the 12.4% fall reported at the time.
relevance: Your steady salary does not stop margin calls or forced selling, so any
  position you cannot hold through a 10% index day is one you may be pushed to sell
  at the worst bid.
written_by: claude-code
---

# Liquidity disappears exactly when you need it

Quoted depth is a fair-weather number. An order book shows what people will trade at right now, and the price on your screen is the midpoint between the best bid and best offer. A market order to buy costs you half the spread, and a market order to sell costs you the other half. On a liquid stock that round trip is small. On a thin one it is not, and it gets worse as the book empties. The depth is supplied mostly by market makers and high-frequency firms. They earn thin margins per trade and quote only while their risk limits allow. When volatility jumps, they widen spreads or pull quotes to protect their own capital. This is rational for them, and it arrives exactly when you need liquidity. Three episodes show the pattern. On 6 May 2010 the Dow fell about 9% intraday and recovered most of it within minutes. Some large-cap stocks briefly printed at a penny because no bids stood nearby. On 1 August 2012 Knight Capital lost roughly $440 million in about 45 minutes after a faulty software deployment, then had to unwind positions into a thinning market. On 5 August 2024 the Nikkei 225 fell 12.4% in one session, its largest one-day fall since 1987, as yen-funded carry trades unwound after the Bank of Japan's 31 July rate rise and weak US jobs data. The mechanism is reflexive. Falling prices trigger margin calls and stop-losses, those force sales, and the sales drain the bids further. Brunnermeier and Pedersen (2009) modelled this as a loop linking market liquidity to traders' funding liquidity.

**Key idea.** Quoted depth is conditional: it vanishes when many holders want out at once, so size positions to the exit, not the entry.

**Hard truth.** Your exit is priced by whoever is still quoting when you sell, which in stress is the fewest people. Retail sells at the bid, which in a crash can sit far below the last price shown. Without spare capital, a 10% gap can force a sale you did not plan.

**Check it yourself:** Download daily closes for the Nikkei 225 for 2 August and 5 August 2024 from JPX or any public data source. Compute the one-day percentage change and confirm it matches the 12.4% fall reported at the time.
