---
id: cry-06
title: Stablecoins and what backs them
track: crypto
track_name: Crypto
scope: Fiat-backed, over-collateralised, algorithmic. One of these has failed repeatedly.
key_idea: A stablecoin is a liability with a promise; its real value is whatever its
  assets fetch when everyone asks for redemption at once.
hard_truth: Holding a stablecoin makes you an unsecured creditor of a company whose
  books you cannot fully inspect. The issuer keeps the reserve interest; you carry
  the peg risk. Runs test the peg exactly when redemption is hardest. Your realistic
  gain is zero; your tail loss is large.
check: Find the latest reserve attestation or report for USDC (Circle) or USDT (Tether)
  on the issuer's website. Add cash plus short-dated US Treasuries as a share of total
  reserves, then note what remains. Also record whether the document is an attestation,
  an audit, or neither.
relevance: As a Tokyo salaried engineer, a yen stablecoin is a claim on a registered
  issuer under Japan's Payment Services Act; check that registration before treating
  it as cash.
written_by: claude-code
---

# Stablecoins and what backs them

A stablecoin holds a $1 price only because something enforces it. Three designs try, and each breaks in its own way.

Fiat-backed tokens such as USDC and USDT are issued against reserves, mostly cash and short-dated US Treasury bills. The issuer promises redemption at $1. Arbitrage holds the peg: if the token trades at $0.99, buyers take it to the issuer for $1. Reserves are usually checked through attestations by accounting firms, which is weaker than a full audit. Tether paid a fine to New York's attorney general in 2021 over misleading statements about its reserves.

Over-collateralised tokens such as DAI lock more crypto than they issue. At a 150% minimum ratio, $100 of DAI needs $150 of collateral. A one-third fall in the collateral's price takes the position to 100%, and it is liquidated. This works in calm markets. In the March 2020 crash, liquidation auctions broke down when network fees spiked, and some collateral sold for almost no DAI.

Algorithmic designs replace reserves with a sister token. Terra's UST, which collapsed in May 2022, was pegged through LUNA: when UST traded below $1, holders could burn it to mint $1 of LUNA. The Anchor lending protocol paid around 19.5% on UST deposits, a rate the system could not sustain. When confidence broke, LUNA was minted in enormous quantities as its price collapsed, and UST fell to around 10 cents. Tens of billions of dollars disappeared within days.

The pattern repeats: the peg is credible only as long as redemption is credible. Japan's yen stablecoins fall under the Payment Services Act, so issuer registration and reserve rules are the first things to check.

**Key idea.** A stablecoin is a liability with a promise; its real value is whatever its assets fetch when everyone asks for redemption at once.

**Hard truth.** Holding a stablecoin makes you an unsecured creditor of a company whose books you cannot fully inspect. The issuer keeps the reserve interest; you carry the peg risk. Runs test the peg exactly when redemption is hardest. Your realistic gain is zero; your tail loss is large.

**Check it yourself:** Find the latest reserve attestation or report for USDC (Circle) or USDT (Tether) on the issuer's website. Add cash plus short-dated US Treasuries as a share of total reserves, then note what remains. Also record whether the document is an attestation, an audit, or neither.
