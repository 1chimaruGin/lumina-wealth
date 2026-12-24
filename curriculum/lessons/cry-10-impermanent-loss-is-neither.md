---
id: cry-10
title: Impermanent loss is neither
track: crypto
track_name: Crypto
scope: It is permanent once you withdraw, and it is a real cost of providing liquidity.
key_idea: Impermanent loss is the price of the pool selling winners and buying losers;
  it becomes permanent when you withdraw at a different ratio.
hard_truth: Most published studies of constant-product pools find LPs on volatile
  pairs trailed simply holding; figures vary by pool and period. You are the slow
  side of informed trades. Gas costs make small positions worse. At zero capital,
  this mostly does not work for you.
check: Using 2√r ÷ (1 + r), confirm the shortfall at r = 4 is 20%. Then state the
  annual fee yield a pool would need to offset that 20% shortfall within one year,
  and compare it with the fee-yield figure shown for one volatile pair on a public
  DEX analytics site.
relevance: With zero capital you cannot fund both sides, so for a salaried engineer
  in Tokyo this stays a mechanism to understand, not an income option.
written_by: claude-code
---

# Impermanent loss is neither

A constant-product pool holds two assets with reserves x and y, keeping x × y fixed. When the external price moves, arbitrageurs trade against the pool until its ratio matches the market. The pool therefore sells the asset that is rising and buys the one that is falling. Nobody decides this; the curve does it.

Measure that against simply holding the same tokens. If one asset's price rises by a factor r relative to the other, the pool's value relative to holding is 2√r ÷ (1 + r). At r = 2 the pool is worth 94.3% of holding, a 5.7% shortfall. At r = 4 it is 80%, a 20% shortfall. At r = 0.25 the shortfall is also 20%. The pool loses whichever direction the price moves.

This is the 'impermanent' part. If the price returns to its starting ratio, the shortfall disappears. Withdraw at any other ratio and it is realized: the gap between your withdrawn value and the value of simply holding is now a loss you cannot recover by waiting. The name suggests a timing problem. It is a structural cost of the position.

Fees are the offset. A pool pays a percentage of each swap's volume, pro rata to your share. Fee tiers are set per pool, for example 0.05%, 0.30% or 1.00% on Uniswap v3, so a volatile pair must generate a lot of volume to cover a 20% shortfall. Whether fees win depends on volume relative to pool size and on how volatile the pair is. The academic framing, loss-versus-rebalancing (Milionis et al., 2022), is more useful: it measures the continuous cost of being picked off by better-informed traders, and it accrues even when prices end where they started, which the impermanent-loss figure cannot show.

**Key idea.** Impermanent loss is the price of the pool selling winners and buying losers; it becomes permanent when you withdraw at a different ratio.

**Hard truth.** Most published studies of constant-product pools find LPs on volatile pairs trailed simply holding; figures vary by pool and period. You are the slow side of informed trades. Gas costs make small positions worse. At zero capital, this mostly does not work for you.

**Check it yourself:** Using 2√r ÷ (1 + r), confirm the shortfall at r = 4 is 20%. Then state the annual fee yield a pool would need to offset that 20% shortfall within one year, and compare it with the fee-yield figure shown for one volatile pair on a public DEX analytics site.
