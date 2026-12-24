---
id: fin-08
title: 'Valuation: discounted cash flow'
track: financing
track_name: Financing
scope: The honest method, and why its inputs are guesses.
key_idea: A DCF is future cash divided by a chosen rate; its precision is borrowed
  from assumptions you cannot verify.
hard_truth: 'Most of the number is terminal value: your guess about growth and discount
  rate. Over 80% of US active large-cap funds trail the index over 15 years (S&P SPIVA
  scorecard, approximate). With no capital, a DCF explains prices; it does not beat
  them.'
check: Using next-year cash of 100 and a discount rate of 6%, compute the terminal
  value at growth of 2% and at growth of 3%. Report the percentage increase, then
  find the S&P SPIVA US scorecard's 15-year underperformance figure for large-cap
  funds and state it.
relevance: 'It changes how you read a broker''s target price: treat it as a sensitivity
  table, not a fact, and check which discount rate and terminal growth it assumes.'
written_by: claude-code
---

# Valuation: discounted cash flow

A discounted cash flow (DCF) model answers one question: what is a stream of future cash worth today? Each year's cash is divided by (1 + r) raised to the number of years away, where r is the return you demand for bearing the risk. Add the results and you have a value.

Almost all of that value sits in the terminal value, a single lump standing in for every year after the forecast window, usually years five to ten. The usual formula is next year's cash flow divided by (r minus g), where g is perpetual growth. Assume 100 of cash next year, r of 6% and g of 2%: the terminal value is 100 / 0.04 = 2,500. Drop r to 5% and it becomes 3,333. One guessed input, moved by a single point, changed the answer by a third.

The inputs are where the real uncertainty lives. Cash flows depend on margins and capital spending you cannot know for 2035. The discount rate is usually built from a government bond yield, plus an equity risk premium, scaled by beta, and every piece is an estimate. A perpetual growth rate above long-run nominal GDP growth implies the company eventually becomes the whole economy, which no company does. In Japan, the 10-year JGB yield has moved far from its near-zero levels in recent years, so any discount rate anchored on it has not stayed still.

What the method honestly does: it forces assumptions into the open so they can be argued with. It does not produce a fair value. Market prices are the aggregate of many such models, each with different guesses, and the disagreement between them is large. A DCF tells you what a price implies, which is more useful than what a price should be.

**Key idea.** A DCF is future cash divided by a chosen rate; its precision is borrowed from assumptions you cannot verify.

**Hard truth.** Most of the number is terminal value: your guess about growth and discount rate. Over 80% of US active large-cap funds trail the index over 15 years (S&P SPIVA scorecard, approximate). With no capital, a DCF explains prices; it does not beat them.

**Check it yourself:** Using next-year cash of 100 and a discount rate of 6%, compute the terminal value at growth of 2% and at growth of 3%. Report the percentage increase, then find the S&P SPIVA US scorecard's 15-year underperformance figure for large-cap funds and state it.
