---
id: mkt-12
title: Implied volatility
track: markets
track_name: Markets & Trading
scope: The market's price for uncertainty, and why buying options before a known event
  rarely works.
key_idea: Option prices encode the market's forecast of volatility, so buying options
  before a known event means paying for the move the crowd already expects.
hard_truth: Event options are sold by professionals who hedge and collect a premium
  that has historically exceeded realized moves on average. Before fees and spreads,
  buyers start behind. Naked selling means losses far larger than the premium, and
  it needs margin you do not have.
check: Compute the straddle for a 100-unit stock at 30% IV over 30 days using straddle
  ≈ 0.8 × σ × √(days/365) × price; you should get about 6.9. Then read the CBOE VIX
  white paper and state the target maturity it uses (30 calendar days) and which options
  it is built from.
relevance: For you, a stock's event option is usually a priced-in bet against professional
  sellers who hedge, and your 8 weekly hours give you no informational edge.
written_by: claude-code
---

# Implied volatility

Take a stock at 100 with 30% implied volatility and one month to expiry. An at-the-money straddle (one call and one put, same strike) costs about 6.9. The common approximation is straddle ≈ 0.8 × σ × √T × price, with T in years: 0.8 × 0.30 × √(30/365) × 100. That price is the market's forecast. The straddle roughly equals the average move, in either direction, that the market expects over the month.

Implied volatility (IV) is the σ you must plug into a pricing model, usually Black-Scholes, to reproduce the traded price. Options are quoted in IV because it makes prices comparable across strikes and expiries. The VIX is the 30-day S&P 500 implied volatility, calculated by CBOE from SPX option prices.

Known events get priced in. Before earnings, IV for expiries spanning the report rises. Afterwards it typically collapses, the so-called vol crush. A call can be right on direction and still lose money, because the realized move must exceed what the premium already priced in, and the IV drop subtracts value on top.

The premium tends to be rich. For decades, S&P 500 implied volatility has on average exceeded subsequently realized volatility. This gap, the variance risk premium, is documented by Carr and Wu (2009). Coval and Shumway (2001) found that at-the-money straddles on S&P 500 futures options earned negative returns on average. The size of the gap varies by year and by stock.

The other side is dealers hedging customer flow, institutions selling covered calls, and funds writing puts for yield. They are paid to warehouse the jump. Japan's listed equivalent is Nikkei 225 options at Osaka Exchange (JPX), with the same mechanics.

**Key idea.** Option prices encode the market's forecast of volatility, so buying options before a known event means paying for the move the crowd already expects.

**Hard truth.** Event options are sold by professionals who hedge and collect a premium that has historically exceeded realized moves on average. Before fees and spreads, buyers start behind. Naked selling means losses far larger than the premium, and it needs margin you do not have.

**Check it yourself:** Compute the straddle for a 100-unit stock at 30% IV over 30 days using straddle ≈ 0.8 × σ × √(days/365) × price; you should get about 6.9. Then read the CBOE VIX white paper and state the target maturity it uses (30 calendar days) and which options it is built from.
