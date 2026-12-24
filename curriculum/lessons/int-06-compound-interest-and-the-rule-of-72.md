---
id: int-06
title: Compound interest and the rule of 72
track: intelligence
track_name: Intelligence
scope: Doubling time, and why the early years feel like nothing is happening.
key_idea: Compounding's output depends on rate and time together, and most of the
  result arrives in the final years, not the early ones.
hard_truth: Fees and tax come off the rate every year, and you don't set it. Japan's
  20.315% on listed-share gains outside NISA is one drain (confirm with NTA). Ordinary
  deposits have mostly paid well under 1%, so doubling takes decades or longer. With
  zero capital, nothing compounds.
check: Compute 72 divided by 6, and ln(2) divided by ln(1.06). Repeat for 1%. Which
  gap between the two methods is bigger, and by how many years?
relevance: With no savings invested, this rule has no yen to work on yet; its use
  for you is checking what fees and taxes do to any future balance.
written_by: claude-code
---

# Compound interest and the rule of 72

Compounding means each year's growth is earned on the whole balance, including last year's growth. The rule of 72 estimates doubling time: divide 72 by the annual rate in percent. At 6%, money doubles in about 12 years (exact figure: 11.9). At 8%, about 9 years. The estimate is accurate between roughly 5% and 12%; at 1% it says 72 years when the true answer is 69.7. Doubling time is the fastest check you can run on any growth claim.

Year-by-year gains show the shape. Assume 1,000,000 yen invested at 7% a year. Year 1 adds 70,000 yen, year 10 about 128,700, year 20 about 253,200, year 30 about 498,000. The first decade of a 30-year run adds roughly 967,000 yen in total; the last decade adds roughly 3,743,000, about 57% of all growth. Each gain is 7% of a balance that keeps getting bigger, so the early years look flat only because the base is small.

The rate matters more than intuition suggests. Over 30 years, 6% turns 1,000,000 yen into about 5.74 million; 7% turns it into about 7.61 million. One percentage point is worth roughly 1.9 million yen from the same starting sum. The formula is balance times (1 + rate) to the power of years, so every extra point compounds too. Quoted returns before fees and tax overstate what you keep.

Compounding creates no return of its own. It only reinvests what the asset pays: interest from a borrower, earnings from a company, or a higher price from the next buyer. The 7% here is an illustration. Long-run studies of developed-market stocks have found real (after-inflation) returns in the mid-single digits, approximately, and they vary by decade.

**Key idea.** Compounding's output depends on rate and time together, and most of the result arrives in the final years, not the early ones.

**Hard truth.** Fees and tax come off the rate every year, and you don't set it. Japan's 20.315% on listed-share gains outside NISA is one drain (confirm with NTA). Ordinary deposits have mostly paid well under 1%, so doubling takes decades or longer. With zero capital, nothing compounds.

**Check it yourself:** Compute 72 divided by 6, and ln(2) divided by ln(1.06). Repeat for 1%. Which gap between the two methods is bigger, and by how many years?
