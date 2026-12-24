---
id: int-11
title: 'Bonds: price, yield, duration'
track: intelligence
track_name: Intelligence
scope: Why bond prices fall when rates rise, made concrete.
key_idea: A bond's price is the present value of fixed payments, so when yields rise,
  the price must fall until the yield on the old price matches the market.
hard_truth: Rate risk is the main risk of most bonds, not a side effect. The US aggregate
  bond index lost roughly 13% in 2022, a year many called safe. Institutions set these
  prices with better data; a retail buyer gets the market price and no edge.
check: Price a 10-year bond with 100 face value, 1 annual coupon, discounted at 2%
  per year, using an online bond calculator set to annual coupons. You should get
  about 91.02. Then compare that to a 3% yield to confirm the roughly 8.9% fall.
relevance: Rising rates cut the market value of any JGB or bond fund held before maturity;
  a salary carries no such exposure, so this matters only if you own bonds.
written_by: claude-code
---

# Bonds: price, yield, duration

A bond is a fixed stream of payments: coupons plus face value at maturity. Its price is the present value of those payments, discounted at the current market yield. When market yields rise, the discount rate rises and the same fixed payments are worth less. The cash flows never change; only the discount rate does. Quote a bond by its yield rather than its price, because yields compare across different coupons and maturities.

Worked example. A 10-year bond with 100 face value and a 1% annual coupon is worth exactly 100 when the market yield is 1%. Raise the market yield to 2%. Each 1 coupon is discounted by 1.02 to the power t, and the 100 principal by 1.02 to the power 10, which is 1.2190. Coupons are worth 8.98 and principal 82.03, so the price is 91.02. The bond still promises the same cash, yet its price fell about 9%.

Duration gives the sensitivity. This bond's modified duration is about 9.35, so the rule of thumb says a 1-point rise in yield cuts price by roughly 9.35%. Duration rises with maturity and falls with coupon size. A 30-year zero-coupon bond has duration near 30, so a 1-point rise at a 2% yield cuts its price by roughly 29%.

The relationship is curved, not straight. Going from 2% to 3% drops the price from 91.02 to 82.94, about 8.9%, a little less than duration predicts. This curvature, called convexity, cushions large moves. If you hold to maturity, the loss is recovered by reinvesting the higher coupons, which takes roughly the bond's duration in years, about nine or ten here.

**Key idea.** A bond's price is the present value of fixed payments, so when yields rise, the price must fall until the yield on the old price matches the market.

**Hard truth.** Rate risk is the main risk of most bonds, not a side effect. The US aggregate bond index lost roughly 13% in 2022, a year many called safe. Institutions set these prices with better data; a retail buyer gets the market price and no edge.

**Check it yourself:** Price a 10-year bond with 100 face value, 1 annual coupon, discounted at 2% per year, using an online bond calculator set to annual coupons. You should get about 91.02. Then compare that to a 3% yield to confirm the roughly 8.9% fall.
