---
id: mkt-10
title: Short selling
track: markets
track_name: Markets & Trading
scope: Limited upside, unlimited downside, and a borrow cost that compounds against
  you.
key_idea: Shorting caps your gain at zero, uncaps your loss, and charges a daily fee,
  so you must be right on both direction and timing.
hard_truth: You cannot short without a funded margin account, so this is closed to
  you in practice. Fees and gap risk hit the short seller first, and your counterparties
  have better data and cheaper financing.
check: On a Japanese broker's margin terms page, find the current lending fee for
  a general-margin stock and the minimum margin deposit for 制度信用. Compute the six-month
  lending cost on a ¥1,000,000 short at the stated annual rate.
relevance: Your zero-capital constraint means you cannot open a short in practice,
  so treat shorting as market mechanics to understand, not a route to income.
written_by: claude-code
---

# Short selling

A short sale is a loan of shares you do not own. You borrow shares, sell them at today's price, and must buy them back later to return them. You profit only if the price falls before you cover.

In Japan, retail short selling runs almost entirely through 信用取引 (margin trading). Under 制度信用 (system margin), shares come from the exchange-linked lending pool and the position must be closed within six months. Under 一般信用 (general margin), the broker lends shares it holds, on terms set by each firm.

Two costs fall only on the short side. The first is the lending fee (貸株料), charged daily while the position is open, whatever the price does. The second is 逆日歩 (reverse daily interest): when a stock is scarce to borrow, the exchange charges shorts a premium that can be large relative to the share price.

The payoff is lopsided. Short a share at ¥1,000 and the best case is ¥1,000 profit, when the company goes to zero. If it rises to ¥3,000, you lose ¥2,000 per share, and nothing caps further losses. A stop-loss order is not a guarantee: an overnight gap fills at the opening price.

Collateral sits in a margin account. When losses erode it below the required level, the broker issues a margin call or closes your position for you.

Who is on the other side? Market makers quoting prices, securities-lending funds earning fees on their holdings, and institutions with research edges. In a study of US data (Boehmer, Jones and Zhang, 2008), heavily shorted stocks subsequently underperformed, and the informative shorting came from institutions, not individuals.

For listed-stock margin trades, gains are taxed under the 20.315% separate taxation regime. Confirm the current rule with the NTA and your broker, because rules change.

**Key idea.** Shorting caps your gain at zero, uncaps your loss, and charges a daily fee, so you must be right on both direction and timing.

**Hard truth.** You cannot short without a funded margin account, so this is closed to you in practice. Fees and gap risk hit the short seller first, and your counterparties have better data and cheaper financing.

**Check it yourself:** On a Japanese broker's margin terms page, find the current lending fee for a general-margin stock and the minimum margin deposit for 制度信用. Compute the six-month lending cost on a ¥1,000,000 short at the stated annual rate.
