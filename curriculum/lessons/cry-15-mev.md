---
id: cry-15
title: MEV
track: crypto
track_name: Crypto
scope: Being front-run by design, and what it extracts from ordinary transactions.
key_idea: On public blockchains, the order of your transaction is a price you pay.
  Bots can buy that order.
hard_truth: You are usually the one paying, not the one competing. Bots use faster
  infrastructure and pay for priority ordering. A small user cannot win this race.
  Private routing only shrinks the loss, and the profit mostly goes to people with
  more speed and capital.
check: 'Find the default slippage setting on any DEX web interface you can open. For
  a $10,000 swap at 0.5% slippage, what is the maximum extra cost in dollars? Answer:
  $50.'
relevance: Crypto gains in Japan are 雑所得 (miscellaneous income, progressive rates).
  MEV costs lower your fill price, not your statement. Confirm tax rules with the
  NTA.
written_by: claude-code
---

# MEV

MEV means Maximal Extractable Value. It is profit that block producers and bots can take by choosing the order of transactions in a block. The term began as Miner Extractable Value in 2019, when the paper Flash Boys 2.0 described it on Ethereum.

Blockchains hold pending transactions in a public waiting area called the mempool. Anyone can read it. Bots read it too.

Worked example. You want to swap $10,000 for token X on a decentralised exchange (DEX, a smart contract that sets prices by a formula). A bot sees your order in the mempool. It buys X first. That buy raises the price 1%. Your $10,000 now buys about 1% fewer tokens, so you lose about $100 in value. Then the bot sells X right after your trade, at the higher price. It keeps most of the gap, minus its fees and gas (the network fee). This is a sandwich attack. Numbers are simplified; real pool sizes change them.

Much of the profit is paid away in fees. Bots bid against each other to get their orders placed first. Validators and block builders collect a large share of those bids. Block space is auctioned.

Scale matters. A 2022 academic study by Qin and colleagues, covering 2020 to early 2021, estimated that MEV on Ethereum extracted hundreds of millions of US dollars. This figure is approximate. Check newer totals from a current source.

MEV is not only sandwiches. Arbitrage bots copy prices between exchanges. Liquidation bots close loans early and take a fee. Each is a different trade, but the idea is the same: whoever orders the block, and who sees first, gets paid.

Some protections exist. A low slippage tolerance (the maximum price change you accept) makes a bad trade fail instead of filling badly. Some wallets and RPC services (the servers your wallet sends transactions to) can send orders privately, so bots cannot see them in the mempool. These reduce losses. They do not remove them.

**Key idea.** On public blockchains, the order of your transaction is a price you pay. Bots can buy that order.

**Hard truth.** You are usually the one paying, not the one competing. Bots use faster infrastructure and pay for priority ordering. A small user cannot win this race. Private routing only shrinks the loss, and the profit mostly goes to people with more speed and capital.

**Check it yourself:** Find the default slippage setting on any DEX web interface you can open. For a $10,000 swap at 0.5% slippage, what is the maximum extra cost in dollars? Answer: $50.
