---
id: int-10
title: The yield curve
track: intelligence
track_name: Intelligence
scope: What the shape of it says, and why people watch it so closely.
key_idea: An inverted yield curve means bond markets expect lower rates ahead, a probabilistic
  warning about the economy, not a dated forecast.
hard_truth: Roughly eight recessions is a tiny sample, so this is a probability, not
  a timer. Equities often kept rising for months after inversion. The signal is public
  and priced within minutes; profiting needs correct timing, which almost nobody demonstrates.
check: On FRED, load series T10Y3M from 2022-01-01 to 2024-12-31, count the business
  days with a negative value, and note the first date it turned negative.
relevance: For a Tokyo salaried engineer, the curve matters mostly through yen loan
  and deposit rates, which set mortgage and savings costs more directly than any trade
  could.
written_by: claude-code
---

# The yield curve

The yield curve plots government bond interest rates against their maturity. Normally a 10-year bond yields more than a 3-month bill, because lenders want extra pay for locking money away. Traders also watch the 10-year against the 2-year, the spread most often quoted in headlines. When short rates rise above long rates, the curve is inverted. Short rates follow the central bank's policy rate and what markets expect it to do. A 10-year yield is roughly the average expected short rate over ten years plus a term premium, the extra compensation for uncertainty about future rates and inflation. So an inversion means bond buyers are pricing cuts ahead, which usually signals expected economic weakness and easing. The transmission is mechanical as well. Banks fund themselves at short rates and lend at long ones. When that spread goes near zero or negative, lending margins shrink and credit tightens. This is why the curve matters to bank share prices and credit conditions, not just to economists. The record: in the US, the 10-year minus 3-month spread, which the New York Fed uses in its recession probability model, has inverted before nearly every recession since the 1960s. Reported lead times run roughly 6 to 24 months, and 1966 is the standard false alarm. These figures are approximate; check the Fed's own papers. The model output is a probability, not a verdict. Japan works the same mechanically, but the BOJ kept short rates near zero for years and ended negative rates only in March 2024. The JGB curve therefore reflected policy choices as much as growth expectations, so read any Japanese curve signal with that distortion in mind.

**Key idea.** An inverted yield curve means bond markets expect lower rates ahead, a probabilistic warning about the economy, not a dated forecast.

**Hard truth.** Roughly eight recessions is a tiny sample, so this is a probability, not a timer. Equities often kept rising for months after inversion. The signal is public and priced within minutes; profiting needs correct timing, which almost nobody demonstrates.

**Check it yourself:** On FRED, load series T10Y3M from 2022-01-01 to 2024-12-31, count the business days with a negative value, and note the first date it turned negative.
