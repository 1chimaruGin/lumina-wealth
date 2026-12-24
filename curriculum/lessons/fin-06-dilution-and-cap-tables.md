---
id: fin-06
title: Dilution and cap tables
track: financing
track_name: Financing
scope: What each round does to your ownership, with the arithmetic.
key_idea: Ownership is a fraction of a pie that grows; each round sells new shares,
  so your percentage falls even when your stake's yen value rises.
hard_truth: Most early-stage companies never reach a priced later round. In modest
  exits, preferred liquidation terms pay investors first, so a 10% common or option
  stake can be worth very little.
check: Open a Japanese listed company's latest 有価証券報告書 on EDINET, find 発行済株式総数 for
  two consecutive years, and compute the percentage change. Then check whether any
  新株発行 or 新株予約権 explains the difference.
relevance: Before valuing a startup stock option grant, ask for the pool size and
  latest post-money valuation, then compute your percentage after the next round.
written_by: claude-code
---

# Dilution and cap tables

Ownership is your share count divided by total shares issued. A funding round creates new shares and sells them to investors. Your count stays fixed and the total grows, so your percentage falls. The rule: stake after = stake before × (1 − new money ÷ post-money valuation).

Worked example. Two founders hold 10,000,000 shares, 100%. Seed round: investors pay 100M JPY at a 400M JPY pre-money valuation. Post-money is 500M JPY, so investors take 20% and the founders drop to 80%.

Option pool: investors usually require an employee option pool, here 10% of post-money, created before they invest. Because it sits inside the pre-money, the founders bear all of it. After the seed: founders 70%, pool 10%, seed investors 20%.

Series A: 200M JPY at 800M JPY pre-money, so 1,000M post. The new investor takes 20%, and everyone else is multiplied by 0.8. Founders: 70% × 0.8 = 56%. Pool 8%, seed 16%, Series A 20%.

On paper, 56% of 1,000M JPY is 560M JPY. Value rose while ownership fell. That is the core mechanic: dilution only costs you relative to a valuation that eventually turns into cash.

Preference terms change the arithmetic. Investors typically hold preferred shares with a liquidation preference, often 1x, so in a sale they recover their money before common holders. Percentage ownership is not the same as proceeds. Japanese companies use 種類株 for preferred shares and 新株予約権 for options; the dilution maths is identical.

Dilution compounds. Three rounds that each sell 20% leave a founder with 0.8³ = 51.2% of the stake they started with.

**Key idea.** Ownership is a fraction of a pie that grows; each round sells new shares, so your percentage falls even when your stake's yen value rises.

**Hard truth.** Most early-stage companies never reach a priced later round. In modest exits, preferred liquidation terms pay investors first, so a 10% common or option stake can be worth very little.

**Check it yourself:** Open a Japanese listed company's latest 有価証券報告書 on EDINET, find 発行済株式総数 for two consecutive years, and compute the percentage change. Then check whether any 新株発行 or 新株予約権 explains the difference.
