---
id: mkt-09
title: Margin calls
track: markets
track_name: Markets & Trading
scope: Forced selling at the worst possible price, by someone who is not you.
key_idea: 'Leverage turns a price move into a deadline: a margin call sells you out
  on the lender''s schedule, at whatever bid the market offers.'
hard_truth: 'Borrowing adds interest and a second risk: your exit is set by the lender''s
  rules, not your thesis, and the buyers who absorb that exit usually pay a discount.
  Margin is closed to you anyway; the 30% deposit is cash you lack.'
check: From your broker's published 委託保証金率 and 最低維持率 for 一般信用 (or its margin-trading
  page), compute the drop d = (initial minus maintenance) divided by (1 minus maintenance)
  that triggers a call, then find the 追証 deadline in its terms. Confirm both against
  the broker's current rules, since they change.
relevance: With no spare yen you cannot post the 30% deposit, so margin is closed
  to you; knowing its mechanics is how you read leveraged products marketed to retail
  investors.
written_by: claude-code
---

# Margin calls

A margin call is a demand for more collateral. Under Japanese 信用取引 (margin trading on listed shares), you post a 委託保証金 (deposit) of at least 30% of the value of shares you buy on credit, and the broker lends the rest. Your 維持率 is your equity divided by the position's market value, and the broker checks it continuously. When it falls below the broker's minimum, often somewhere between 20% and 30% depending on broker and stock, you receive a 追証 (additional margin) demand with a short deadline. If you do not pay, the broker closes positions itself, choosing timing and price without regard to your view.

Run the arithmetic. Deposit 30%, borrow 70%, and let the price fall by d. Per unit of original position, equity becomes 0.3 minus d and position value becomes 1 minus d. At a 20% minimum, the call arrives after a 12.5% drop. Interest, fees and haircut rules shift the figure, but the structure holds: your leverage sets how small a move ends your position.

The forced seller is not reconsidering anything. It sells whatever bid exists, in size, at the moment the rule trips. Other leveraged holders face the same rule, so falling prices raise the call rate, which forces more sales, which pushes prices lower. Brunnermeier and Pedersen (2009) modelled this feedback loop. The buyer on the other side is whoever has cash and can take the position at a discount: a market maker or a patient investor who knows the liquidation is mechanical.

The scale is not hypothetical. Long-Term Capital Management ran balance-sheet leverage of roughly 25 to 1 in 1998. After Russia's default its positions could not be unwound quickly, and a group of banks put in about $3.6bn, coordinated by the New York Fed, to avoid disorderly sales.

**Key idea.** Leverage turns a price move into a deadline: a margin call sells you out on the lender's schedule, at whatever bid the market offers.

**Hard truth.** Borrowing adds interest and a second risk: your exit is set by the lender's rules, not your thesis, and the buyers who absorb that exit usually pay a discount. Margin is closed to you anyway; the 30% deposit is cash you lack.

**Check it yourself:** From your broker's published 委託保証金率 and 最低維持率 for 一般信用 (or its margin-trading page), compute the drop d = (initial minus maintenance) divided by (1 minus maintenance) that triggers a call, then find the 追証 deadline in its terms. Confirm both against the broker's current rules, since they change.
