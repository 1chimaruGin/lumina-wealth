---
id: int-07
title: Present value and discounting
track: intelligence
track_name: Intelligence
scope: Why ¥1,000,000 in ten years is not ¥1,000,000, and how to price that.
key_idea: A future payment is worth its face value divided by what equally risky money
  earns, compounded over the wait.
hard_truth: 'The rate is the market''s consensus, so discounting gives no edge. Beating
  it after fees is hard: SPIVA US data show roughly nine in ten active large-cap funds
  trailing their index over fifteen years (approximate). Without savings you cannot
  buy the average either.'
check: Look up the Japanese 10-year government bond yield for a recent date on the
  Ministry of Finance's interest rate data page (財務省 金利情報), then compute ¥1,000,000
  ÷ (1 + yield)^10. Report the result and the yield you used.
relevance: Pay raises and bonuses arriving over years are worth less than their headline
  yen, so compare any multi-year offer by present value.
written_by: claude-code
---

# Present value and discounting

A ¥1,000,000 payment due in ten years is worth ¥1,000,000 divided by (1 + r) to the power of 10, where r is the return available on money of equal risk. At r = 1%, it is worth ¥905,287 today. At 2%, ¥820,348. At 5%, ¥613,913. The exponent amplifies small differences: moving from 2% to 5% removes ¥206,435 of value, about a fifth of the face amount.

The rate is not a preference. It is the return the market demands for bearing that specific risk. A government bond that pays on schedule carries a low r; a company's future profits, which may never arrive, carries a high one. So a share price is the present value of expected future cash flows. Change r and the price moves even when the company's cash flows do not change at all. That is why bond prices fall when yields rise, and why long-dated assets are the most sensitive.

The same arithmetic runs forwards as compounding. ¥100,000 at 5% for ten years becomes about ¥162,890. Discounting and compounding are one formula read in two directions, so any 'cheap' future payment is only cheap relative to the rate you insist on. Choosing that rate is the whole argument: a rate of 0% makes ¥1,000,000 in 2036 equal to today's ¥1,000,000, which is almost never the right assumption.

Price is the discounted sum of expected cash flows, so it can stay low for decades when either the cash flows or the rate disappoint. The Nikkei 225 closed at 38,915 on 29 December 1989 and did not regain that closing high until 22 February 2024, about 34 years later, in nominal yen.

**Key idea.** A future payment is worth its face value divided by what equally risky money earns, compounded over the wait.

**Hard truth.** The rate is the market's consensus, so discounting gives no edge. Beating it after fees is hard: SPIVA US data show roughly nine in ten active large-cap funds trailing their index over fifteen years (approximate). Without savings you cannot buy the average either.

**Check it yourself:** Look up the Japanese 10-year government bond yield for a recent date on the Ministry of Finance's interest rate data page (財務省 金利情報), then compute ¥1,000,000 ÷ (1 + yield)^10. Report the result and the yield you used.
