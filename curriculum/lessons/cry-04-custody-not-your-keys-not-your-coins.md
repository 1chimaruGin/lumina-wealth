---
id: cry-04
title: 'Custody: not your keys, not your coins'
track: crypto
track_name: Crypto
scope: What self-custody actually means operationally, and how people lose everything
  to it.
key_idea: Self-custody means you become your own bank, securing everything yourself;
  a single operational mistake is permanent and irreversible.
hard_truth: Securing this yourself requires infrastructure and discipline most people
  lack. A single mistake—forgotten password, phishing, typo—means permanent loss.
  If your entire net worth fits in one wallet, you cannot afford self-custody. Most
  cryptocurrency losses come from operator error, not theft.
check: On a Bitcoin or Ethereum block explorer (blockchain.com, etherscan.io), locate
  a wallet address that received funds more than five years ago but has never initiated
  a transaction. Verify the current balance. Confirm whether any recovery mechanism
  exists if the private key is lost.
relevance: With limited capital, a single custody mistake costs you everything your
  yen has bought. You have zero margin for operational error.
written_by: claude-code
---

# Custody: not your keys, not your coins

Self-custody means you hold the private cryptographic key that authorizes all transactions from an address. When you own that key, only you can move the money. When you do not own it—when it's held by an exchange, a custodian, or a bank—they control the money, and you have a claim against them.

The appeal is clear: no intermediary, no counterparty risk, money that moves only with your permission. The reality is operational: you become responsible for every aspect of the infrastructure.

Cryptocurrency losses from custody failures run into billions annually—lost or compromised private keys contribute substantially to total crypto losses. Exact figures remain unclear because many losses are never disclosed.

The failure modes are mundane. Forgotten seed phrases (the mnemonic backup of your key). Hardware wallets failing without readable backups. Typos in wallet addresses, sending coins to inaccessible addresses forever. Malware or phishing stealing keys from devices where they were first generated. Fires or water damage destroying physical backups. A spouse finding a seed phrase after death, with no way to verify its validity.

Here is the hard part: there is no recovery mechanism. No freeze, no reversal, no password reset, no insurance. A lost or stolen key is gone. Permanently.

The operational burden is substantial. Safe key generation requires an air-gapped machine or at minimum a clean device. Backups must be stored in multiple locations but kept secure—a contradiction in practice. Verification that coins arrived at the correct address requires reading a blockchain yourself. Using a key means exposing it on a device that might be compromised.

For someone with limited capital, the risk is catastrophic. A single operational mistake—a malware infection, a typo, a destroyed backup—means total loss of whatever you have invested.

Most people without professional security infrastructure should not self-custody significant amounts.

**Key idea.** Self-custody means you become your own bank, securing everything yourself; a single operational mistake is permanent and irreversible.

**Hard truth.** Securing this yourself requires infrastructure and discipline most people lack. A single mistake—forgotten password, phishing, typo—means permanent loss. If your entire net worth fits in one wallet, you cannot afford self-custody. Most cryptocurrency losses come from operator error, not theft.

**Check it yourself:** On a Bitcoin or Ethereum block explorer (blockchain.com, etherscan.io), locate a wallet address that received funds more than five years ago but has never initiated a transaction. Verify the current balance. Confirm whether any recovery mechanism exists if the private key is lost.
