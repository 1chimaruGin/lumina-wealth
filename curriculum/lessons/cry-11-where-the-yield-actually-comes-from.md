---
id: cry-11
title: Where the yield actually comes from
track: crypto
track_name: Crypto
scope: Lending, staking, token emissions, or someone else's deposit. Only some of
  these are sustainable.
key_idea: 'Every crypto yield is a transfer from a specific payer: borrowers, validators
  through dilution, new token buyers, or a custodian''s risk-taking. Name the payer.'
hard_truth: The sustainable sources pay roughly bond-like returns before smart-contract
  and custody risk, and with no capital they earn you nothing. The high advertised
  numbers are paid by new buyers or someone else's risk; when inflows stop, retail
  holders are last in line.
check: Calculate (1.40 × 0.45) − 1 for a 40% APY paid in a token that falls 55% over
  the year. Then pull a live protocol's token emission rate and fee revenue from a
  public dashboard and compare them.
relevance: Crypto staking and lending income is taxed as 雑所得 at progressive rates
  on top of your salary, up to about 55% combined at the top bracket; confirm the
  current rates with NTA.
written_by: claude-code
---

# Where the yield actually comes from

Every yield is a payment from somewhere. There are four sources, and only some of them are paid from real economic activity.

1. Borrowers. In DeFi lending (Aave, Compound), people post collateral and borrow, paying interest. Rates rise when borrowing demand exceeds the deposits available; the rate is set by a utilisation curve, not a promise. Yield here is a real transfer from leveraged traders and borrowers. It is the most honest of the four because a named party pays it in a named asset.

2. Staking. Ethereum pays validators newly issued ETH plus transaction fees. Issuance is set by protocol rules; the reward rate falls as more ETH is staked. Recently roughly 2.5–3.5% a year (approximate; check a live dashboard). Most of it is newly minted ETH, so it is paid by diluting other holders rather than by a borrower.

3. Token emissions. A protocol pays its own token to depositors. The advertised APY is quoted in that token, so it stays high while the token falls. Your real return in yen is roughly (1 + APY) × (price change) − 1. Emissions are the main source of triple-digit figures on protocol dashboards. They are a transfer from new buyers to earlier holders, and they last only while new money keeps arriving.

4. Someone else's deposit. A custodian lends your coins to others and pays you a share. You now hold an unsecured claim on that company. Celsius and BlockFi paid depositor yields, then filed for bankruptcy in 2022. FTX's collapse the same year showed customer funds lent to an affiliate. Anchor promised about 19.5% on UST until Terra collapsed in May 2022.

Test any yield by asking who pays it and whether they can keep paying.

**Key idea.** Every crypto yield is a transfer from a specific payer: borrowers, validators through dilution, new token buyers, or a custodian's risk-taking. Name the payer.

**Hard truth.** The sustainable sources pay roughly bond-like returns before smart-contract and custody risk, and with no capital they earn you nothing. The high advertised numbers are paid by new buyers or someone else's risk; when inflows stop, retail holders are last in line.

**Check it yourself:** Calculate (1.40 × 0.45) − 1 for a 40% APY paid in a token that falls 55% over the year. Then pull a live protocol's token emission rate and fee revenue from a public dashboard and compare them.
