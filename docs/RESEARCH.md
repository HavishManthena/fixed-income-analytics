# Research notes: Fixed Income Analytics

Price fixed-coupon bonds, quantify yield sensitivity, and fit transparent interest-rate curves.

## Methodology
Discount regular coupon cash flows with the quoted annual yield compounded at coupon frequency. Modified duration is minus the first price derivative divided by price; convexity is the second derivative divided by price. DV01 approximates the loss from a one-basis-point increase in yield. For annual consecutive par rates, discount factors solve par coupon bonds recursively. The Nelson–Siegel function models level, slope and curvature using a positive decay parameter.

## Research evidence
- [Nelson and Siegel (1987), Parsimonious Modeling of Yield Curves (working paper)](https://www.nber.org/papers/w1594). Motivates a low-dimensional curve representation; we fit candidate decay starts rather than claiming an exact replication.
- [U.S. Treasury, Daily Treasury Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202412&type=daily_treasury_yield_curve). Official constant-maturity par rates are indicative, interpolated rates. The real-data study uses a descriptive fit to par rates, not a zero-coupon curve.
- [Treasury rate archives](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rate-archives). Source for broader future analysis.

## Interpretation and failure conditions
Regular schedules omit accrued interest, day-count rules, settlement, callable provisions and credit spread/recovery effects. Duration is local and convexity only second order. The simple annual bootstrap requires consecutive annual par yields; do not feed the irregular Treasury grid into it. A Nelson–Siegel fit is not an arbitrage-free term-structure model. The four selected official rows are not a historical backtest.

## Next experiment
Ingest complete official snapshots, implement actual day-count and settlement rules, and validate prices against independently computed bond cash flows.
