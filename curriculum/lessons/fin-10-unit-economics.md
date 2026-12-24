---
id: fin-10
title: Unit economics
track: financing
track_name: Financing
scope: CAC, LTV and payback period — the numbers that decide viability.
key_idea: Acquisition pays only if lifetime gross profit per customer exceeds acquisition
  cost, and payback is short enough to fund the next customer.
hard_truth: Most LTV figures rest on churn nobody has measured yet. Ad platforms sell
  the clicks, so you pay their price, not yours. With no capital, the payback gap
  is paid in your own time and savings. Most small attempts never measure LTV.
check: Find the monthly price of a subscription you could buy in Japan on its official
  pricing page. Assuming 60% gross margin and 5% monthly churn, compute its LTV, then
  the maximum CAC that still gives a 3:1 LTV:CAC ratio.
relevance: Acquisition costs you cash before any yen returns, so with no spare capital,
  payback period decides viability before any ratio does.
written_by: claude-code
---

# Unit economics

Three numbers decide whether a customer-acquisition business can work. CAC is total sales and marketing spend in a period divided by new customers won in that period. LTV is the gross profit one customer generates before leaving. For a subscription, that is roughly monthly price times gross margin, divided by monthly churn. Payback period is CAC divided by monthly gross profit: the months until a customer repays what it cost to win them.

Worked example, with invented inputs you can swap: price ¥2,000 a month, 80% gross margin, so ¥1,600 gross profit monthly. Churn of 5% a month implies an average life of 20 months, so LTV is ¥32,000. If CAC is ¥15,000, LTV:CAC is about 2.1 and payback is about 9.4 months.

Cash goes out first. The ¥15,000 leaves on day one and returns at ¥1,600 a month, so every customer is financed for about nine months, and that gap multiplies with each month's new customers.

Two rules of thumb circulate in SaaS: LTV:CAC of at least 3:1 and payback under 12 months. They are practitioner conventions, not laws, and work only as a first screen.

The formula is fragile. Halving churn doubles LTV, and churn is the input most often guessed, because a new product has few customers old enough to have left. Undiscounted LTV ignores that ¥32,000 arriving over twenty months is worth less today. CAC is usually measured blended across channels, which hides the one channel that actually works. Ad platforms price clicks in auctions, and the marginal customer usually costs more than the average one. Ask what each number is based on, and whose data it is.

**Key idea.** Acquisition pays only if lifetime gross profit per customer exceeds acquisition cost, and payback is short enough to fund the next customer.

**Hard truth.** Most LTV figures rest on churn nobody has measured yet. Ad platforms sell the clicks, so you pay their price, not yours. With no capital, the payback gap is paid in your own time and savings. Most small attempts never measure LTV.

**Check it yourself:** Find the monthly price of a subscription you could buy in Japan on its official pricing page. Assuming 60% gross margin and 5% monthly churn, compute its LTV, then the maximum CAC that still gives a 3:1 LTV:CAC ratio.
