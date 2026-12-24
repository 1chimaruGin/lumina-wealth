---
id: cry-07
title: Ethereum and smart contracts
track: crypto
track_name: Crypto
scope: Programmable settlement, and why code being law cuts both ways.
key_idea: A smart contract is a public program that moves value by its code, so its
  bugs and its governance are the real risk to understand.
hard_truth: Ethereum pays you nothing for using it; yield comes from fees paid by
  other users, new issuance, or speculation. Validators need 32 ETH. Smart-contract
  losses usually fall on depositors, with no insurer or court to reverse them.
check: Open any recent ETH transfer on etherscan.io. Record gas used and the effective
  gas price, multiply them, and convert the result to yen at that day's rate. Then
  find the 'Burnt Fees' line and state what share of the total fee was burned.
relevance: Your backend skills transfer to reading contracts, but ETH you hold is
  taxed as 雑所得 (progressive), not the flat 20.315% used for listed shares; confirm
  with NTA.
written_by: claude-code
---

# Ethereum and smart contracts

Ethereum is a shared ledger where anyone can deploy a program, called a smart contract, that holds balances and executes rules without a bank or operator. Every node runs the same code, so a transaction's outcome is whatever the code says. The only trusted party is the network's consensus. Reading the source tells you what the code does, not whether it is safe.

Computation is metered in gas. Each operation costs a fixed number of gas units, and you pay units times a price, settled in ETH. Since the London upgrade in August 2021 (EIP-1559), part of each fee is burned and the base fee rises and falls with block demand. Since The Merge in September 2022, the chain is secured by validators who lock 32 ETH each, earning issuance and fees and losing stake for provable misbehaviour.

Tokens are contracts too. An ERC-20 token is essentially a mapping from addresses to balances plus transfer rules. Each transfer is a state change recorded by the chain, with no intermediary to call when something goes wrong. Stablecoins, lending pools and decentralised exchanges are also contracts, so one bug can move real value in seconds.

The catch is that the rules are public and automatic but often immutable. In June 2016 an attacker drained roughly 3.6 million ETH from The DAO through a reentrancy flaw: the contract sent funds before updating its balance, so the attacker's callback withdrew again and again. The community hard-forked to return the funds, while holdouts kept the original chain as Ethereum Classic. 'Code is law' lost in practice; humans edited the ledger.

**Key idea.** A smart contract is a public program that moves value by its code, so its bugs and its governance are the real risk to understand.

**Hard truth.** Ethereum pays you nothing for using it; yield comes from fees paid by other users, new issuance, or speculation. Validators need 32 ETH. Smart-contract losses usually fall on depositors, with no insurer or court to reverse them.

**Check it yourself:** Open any recent ETH transfer on etherscan.io. Record gas used and the effective gas price, multiply them, and convert the result to yen at that day's rate. Then find the 'Burnt Fees' line and state what share of the total fee was burned.
