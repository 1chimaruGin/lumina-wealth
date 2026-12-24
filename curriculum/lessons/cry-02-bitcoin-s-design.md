---
id: cry-02
title: Bitcoin's design
track: crypto
track_name: Crypto
scope: Fixed supply, proof of work, and the specific problem it was built to solve.
key_idea: Fixed supply and proof-of-work create a ledger no single entity can falsify,
  solving digital-cash double-spending without a bank.
hard_truth: 'Bitcoin''s design solves a 2008 ledger problem, not zero-capital income
  generation. Fixed supply creates zero-sum transfers: your profit requires someone
  else buying higher. Without capital, this mechanism offers nothing to deploy.'
check: Look up current Bitcoin circulating supply on blockchain.com or a similar explorer;
  verify it matches the 21 million cap and identify the scheduled date of the next
  halving.
relevance: As a learner without capital, understanding Bitcoin's mechanics (proof
  of work, fixed supply, the problem it solves) matters more than price speculation.
written_by: claude-code
---

# Bitcoin's design

Bitcoin's core innovation is solving double-spending without a bank: proving you own a coin by proving you did computational work to create the ledger entry. Satoshi Nakamoto published the whitepaper in October 2008, during the financial crisis, to address the specific problem of digital cash requiring trusted intermediaries.

The mechanism: every 10 minutes, a new block is added to the ledger. Miners compete to solve a computational puzzle; the first to solve it gets to add the block and receives newly minted bitcoin as reward. The puzzle difficulty adjusts every 2,016 blocks (roughly 2 weeks) to keep block time constant. This is proof of work — the entire chain's history is secured by the cumulative computational effort required to rewrite it. To alter a single transaction from a year ago, you would need to re-solve every puzzle from that point forward, faster than the network adds new blocks. This is computationally infeasible.

Supply is algorithmically capped at 21 million coins. Early blocks generated 50 coins; the reward halves every 210,000 blocks (approximately every 4 years). The first halving was November 2012 (25 coins). Second: July 2016 (12.5 coins). Third: May 2020 (6.25 coins). Fourth: April 2024 (3.125 coins). This schedule is baked into the protocol — no vote, no negotiation, no exceptions. By 2140, virtually all coins will be mined.

As of mid-2025, approximately 21.4 million bitcoins exist. The network consumes roughly 150–200 terawatt-hours annually, more than some nations produce.

The fixed supply and proof-of-work mechanism create a system where control is distributed and history cannot be retroactively changed. This solves the ledger problem. It does not solve how you get the coins in the first place, or why anyone accepts them in payment.

**Key idea.** Fixed supply and proof-of-work create a ledger no single entity can falsify, solving digital-cash double-spending without a bank.

**Hard truth.** Bitcoin's design solves a 2008 ledger problem, not zero-capital income generation. Fixed supply creates zero-sum transfers: your profit requires someone else buying higher. Without capital, this mechanism offers nothing to deploy.

**Check it yourself:** Look up current Bitcoin circulating supply on blockchain.com or a similar explorer; verify it matches the 21 million cap and identify the scheduled date of the next halving.
