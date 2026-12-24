---
id: cry-03
title: Proof of work versus proof of stake
track: crypto
track_name: Crypto
scope: Two ways to make lying expensive, with different failure modes.
key_idea: Proof of work makes dishonesty expensive through computation; proof of stake
  makes it expensive through capital. Each has different risks.
hard_truth: Mining requires expensive hardware and electricity. Staking requires 32
  ETH (~$75k). Both demand capital you lack. This is structural to consensus design,
  not a fixable flaw.
check: On Etherscan (etherscan.io), find current total ETH staked. Divide by 32 to
  count validators. This number shows how many people or entities control Ethereum
  consensus.
relevance: As a salaried engineer without capital, you cannot mine or stake. This
  explains why consensus mechanisms create capital barriers and why speculation replaces
  participation for you.
written_by: claude-code
---

# Proof of work versus proof of stake

Bitcoin's proof of work uses consensus built on computational cost. Miners compete to solve a puzzle: hash a block header repeatedly until finding one below a target difficulty. The winner broadcasts the block, everyone verifies it (cheap), and earns the block reward and transaction fees. The cost is real electricity. Bitcoin consumed approximately 120 terawatt-hours in 2023—comparable to Argentina's total energy use. You cannot fake a valid block without redoing that work from scratch.

Ethereum switched to proof of stake in September 2022. Instead of a computational race, validators stake 32 ETH as collateral to earn the right to propose blocks. The blockchain randomly selects validators weighted by stake size. If a validator proposes conflicting blocks or acts dishonestly, the protocol slashes part or all of their stake. The cost is not electricity but capital: you lock up 32 ETH (~$75,000 when ETH traded at $2,343 in October 2024; it has ranged from $600 to $4,000) for the chance to earn transaction fees and staking rewards.

The mechanisms achieve the same goal—making dishonesty expensive—but have opposite failure modes.

PoW concentrates mining power in places with cheap electricity and bulk capital for hardware. It is cryptographically secure; an attacker would need to control 51% of current hash power, which costs billions in equipment and electricity. The puzzle solves no real problem. It exists only to burn resources verifiably.

PoS concentrates power in wealthy validators who can afford large stakes. It uses vastly less energy but creates capital concentration. An attacker needs to acquire 51% of staked coins—expensive, but not an arms race. Once they own the coins, they control the chain.

Neither system allows a person with zero capital to earn returns through participation.

**Key idea.** Proof of work makes dishonesty expensive through computation; proof of stake makes it expensive through capital. Each has different risks.

**Hard truth.** Mining requires expensive hardware and electricity. Staking requires 32 ETH (~$75k). Both demand capital you lack. This is structural to consensus design, not a fixable flaw.

**Check it yourself:** On Etherscan (etherscan.io), find current total ETH staked. Divide by 32 to count validators. This number shows how many people or entities control Ethereum consensus.
