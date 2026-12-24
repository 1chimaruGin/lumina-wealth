---
id: cry-08
title: Gas and fees
track: crypto
track_name: Crypto
scope: You are bidding for block space against everyone else.
key_idea: Blockchain fees are a repricing auction for scarce block space, so urgency
  sets the price.
hard_truth: Fees rise exactly when everyone else is panicking, so the people who must
  act fastest pay the most. Bots skim value from ordinary trades through transaction
  ordering, and a higher tip mostly buys a faster lane, not safety.
check: Open a recent Ethereum block on a block explorer such as etherscan.io and note
  its base fee in gwei. Multiply that by 21,000, divide by 1,000,000,000, and you
  get the ETH cost of a plain transfer at that moment. Convert it to JPY at a rate
  you look up, and confirm the 12.5% per-block base fee chang…
relevance: On-chain costs float with global demand and are paid in ETH, so a yen budget
  for any transfer must allow for spikes you cannot schedule around.
written_by: claude-code
---

# Gas and fees

Ethereum produces a block roughly every 12 seconds, and each block has a fixed capacity measured in gas. A plain ETH transfer uses 21,000 gas. A typical token transfer or swap uses several times that. Every transaction states how much it will pay per unit of gas. Since EIP-1559 went live in August 2021, the protocol sets a base fee that moves with demand: if the previous block was fuller than its target, the base fee rises by up to 12.5%; if emptier, it falls by up to 12.5%. The base fee is burned, which destroys the ETH rather than paying it to validators. Above it sits a priority tip, paid to the block producer. Tips are the lever you pull to get included sooner.

Your cost is gas used multiplied by (base fee plus tip), denominated in ETH. You pay this whether the transaction succeeds or reverts, since a failed transaction still consumed computation.

Think of it as a continuous auction for scarce space, with a price that resets block by block. When demand is low, fees are trivial. When a popular mint, liquidation cascade or market crash hits, the base fee compounds upward within minutes, because each full block raises the next block's price.

Who is on the other side? Mostly other users with time-sensitive needs, plus automated searchers that pay tips to reorder or sandwich trades for profit. This extraction is called MEV, and it is a real transfer of value from ordinary traders to whoever controls ordering. Bitcoin uses a simpler version: users bid satoshis per virtual byte, and the miner keeps the lot.

**Key idea.** Blockchain fees are a repricing auction for scarce block space, so urgency sets the price.

**Hard truth.** Fees rise exactly when everyone else is panicking, so the people who must act fastest pay the most. Bots skim value from ordinary trades through transaction ordering, and a higher tip mostly buys a faster lane, not safety.

**Check it yourself:** Open a recent Ethereum block on a block explorer such as etherscan.io and note its base fee in gwei. Multiply that by 21,000, divide by 1,000,000,000, and you get the ETH cost of a plain transfer at that moment. Convert it to JPY at a rate you look up, and confirm the 12.5% per-block base fee chang…
