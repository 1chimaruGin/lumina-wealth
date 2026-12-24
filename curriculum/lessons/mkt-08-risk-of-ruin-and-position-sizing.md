---
id: mkt-08
title: Risk of ruin and position sizing
track: markets
track_name: Markets & Trading
scope: How a positive-expectancy strategy still bankrupts you if the bets are too
  large.
key_idea: A positive edge only pays if you survive its variance; bet size, not the
  edge, decides whether you ever reach the long run.
hard_truth: Few retail traders have an edge against market makers and funds. In a
  2019 Brazilian study (Chague et al.), roughly 97% of day traders who persisted beyond
  300 days lost money. Sizing cannot create an edge; it only sets how long you survive
  without one.
check: Using the formula in the lesson, compute (49/51)^20 on a calculator. Confirm
  it is about 0.45, then check the FSA's current retail FX leverage limit and compute
  the adverse move that exhausts margin at that multiple.
relevance: With no capital, sizing is theory for now; the binding question is whether
  any edge exists, testable on historical data before a yen is at risk.
written_by: claude-code
---

# Risk of ruin and position sizing

Take a bet that wins 51% of the time at even money: a 2% edge per bet. If you risk 1% of your bankroll each time, the chance you ever hit zero, with unlimited bets, is (49/51)^100 ≈ 1.8%. Risk 2% and it is (49/51)^50 ≈ 13.5%. Risk 5% and it is (49/51)^20 ≈ 45%. This is the gambler's-ruin result. The exponent is your bankroll measured in bet-sized units. The edge never changed, only the size did, and ruin rises steeply with it. An edge tells you where the average outcome goes. Sizing decides whether your path survives long enough to get there. Growth has its own ceiling. Kelly (1956) showed that long-run log growth peaks at a bet fraction equal to the edge divided by the odds. For our 51% bet that is 2%. For a 60/40 even-money bet the peak is 20%. Betting 40% on that bet gives roughly zero long-run growth. Betting 50% gives about −3.4% expected log growth per bet, so the bankroll shrinks over time even though every bet has positive expectancy. Practitioners bet well below full Kelly, because the edge is itself an estimate and overestimating it pushes you past the peak. Real market edges, where they exist, are far smaller than 2% per trade, so estimation error is the bigger practical danger. Leverage removes the sizing constraint. Japanese retail FX (店頭FX) is capped at 25x for major pairs under FSA rules, so a 4% adverse move wipes out the margin, and spreads make it sooner. The cap is a ceiling, not a sizing rule. Confirm the current limit with the FSA.

**Key idea.** A positive edge only pays if you survive its variance; bet size, not the edge, decides whether you ever reach the long run.

**Hard truth.** Few retail traders have an edge against market makers and funds. In a 2019 Brazilian study (Chague et al.), roughly 97% of day traders who persisted beyond 300 days lost money. Sizing cannot create an edge; it only sets how long you survive without one.

**Check it yourself:** Using the formula in the lesson, compute (49/51)^20 on a calculator. Confirm it is about 0.45, then check the FSA's current retail FX leverage limit and compute the adverse move that exhausts margin at that multiple.
