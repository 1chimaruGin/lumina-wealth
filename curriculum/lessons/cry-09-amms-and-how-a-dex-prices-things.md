---
id: cry-09
title: AMMs and how a DEX prices things
track: crypto
track_name: Crypto
scope: Constant-product market making, explained with the actual arithmetic.
key_idea: An AMM sets price by keeping the product of reserves constant, so the pool's
  price comes from arbitrage, and liquidity providers pay for being tradable.
hard_truth: Fee income must beat impermanent loss, and analyses of Uniswap v2 pools
  have generally found that many liquidity providers earned less than simply holding
  the tokens; treat that as approximate. Arbitrageurs capture the gap from stale prices,
  while as a swapper you pay fees and slippage.
check: Using the formula loss = 2√r/(1+r) − 1, where r is the new price divided by
  the old, confirm the 5.7% loss for a 2x move and compute the loss for a 4x move.
  Then find the swap fee tier for Uniswap v2 in its official documentation and confirm
  it is 0.3%.
relevance: 'For a salaried engineer with zero capital, this is a mechanism to understand,
  not a route to income: you cannot fund a position, and as a swapper you pay the
  pool''s fee and slippage.'
written_by: claude-code
---

# AMMs and how a DEX prices things

A constant-product AMM holds two token reserves, x and y, and keeps their product fixed: x × y = k. There is no order book. The price is the ratio y/x. Example: a pool holds 100 ETH and 200,000 USDC. So k = 20,000,000 and the price is 2,000 USDC per ETH. Buy 1 ETH. To keep k, the pool must end with 99 ETH and 20,000,000 ÷ 99 = 202,020.20 USDC. You pay 2,020.20 USDC, an average 1% above the quoted 2,000. Larger trades move the price further: buying 10 ETH costs 22,222.22 USDC, an average 11% above quote. Each swap also pays a fee into the pool; Uniswap v2 charged 0.3%, so k grows slowly as fees accrue. Liquidity providers deposit both tokens and collect those fees. Now suppose the outside market moves ETH to 4,000. Arbitrageurs trade against the pool until its ratio matches 4,000. The pool ends with about 70.71 ETH and 282,843 USDC, worth 565,685 USDC at 4,000. Holding the original 100 ETH and 200,000 USDC would be worth 600,000. The 5.7% gap is impermanent loss. It is not a fee. It is the pool selling the asset that rose and buying the one that fell. The loss depends only on the price ratio r: 2√r/(1+r) − 1. Direction does not matter, only the size of the move. A fourfold rise, 2,000 to 8,000, gives 20%. Fee income must exceed this loss, and it scales with trading volume relative to pool size, not with the price move. The pool's price comes from arbitrage, not from its own demand: whoever trades against the stale price first takes the difference.

**Key idea.** An AMM sets price by keeping the product of reserves constant, so the pool's price comes from arbitrage, and liquidity providers pay for being tradable.

**Hard truth.** Fee income must beat impermanent loss, and analyses of Uniswap v2 pools have generally found that many liquidity providers earned less than simply holding the tokens; treat that as approximate. Arbitrageurs capture the gap from stale prices, while as a swapper you pay fees and slippage.

**Check it yourself:** Using the formula loss = 2√r/(1+r) − 1, where r is the new price divided by the old, confirm the 5.7% loss for a 2x move and compute the loss for a 4x move. Then find the swap fee tier for Uniswap v2 in its official documentation and confirm it is 0.3%.
