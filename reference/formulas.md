# Formulas

Every example below was recalculated. The [app](../app) does the arithmetic for you.

| Question | Formula | Example |
|---|---|---|
| Where is a GC level on my chart? | GC level − (GC now − spot now) | 3,625.0 − (3,610.7 − 3,594.5) = 3,608.8 |
| Who attacked? | Delta = buys at the ask − sells at the bid | 180 − 120 = +60 |
| Is it a buy imbalance? | Ask ÷ bid one tick lower | 45 ÷ 14 = 3.2 |
| Where is the middle? | (high + low) ÷ 2 | (2,040 + 2,000) ÷ 2 = 2,020 |
| Where is the pivot? | (high + low + close) ÷ 3 | (2,040 + 2,000 + 2,030) ÷ 3 = 2,023.33 |
| First pivot resistance | 2 × pivot − low | 2,046.67 |
| First pivot support | 2 × pivot − high | 2,006.67 |
| 61.8% pullback of a rise | high − 0.618 × (high − low) | 2,440 − 0.618 × 40 = 2,415.28 |
| Reward against risk | target distance ÷ stop distance | 70.4 ÷ 38.0 = 1.85 |
| How many ounces? | money at risk ÷ (stop + costs) | 50 ÷ (10 + 0.5) = 4.76 |
| How many lots? | ounces ÷ your broker’s ounces per lot, rounded down | 4.76 ÷ 100 = 0.04 |
| Target first, no skill? | stop ÷ (stop + target) | 10 ÷ 30 = 33.3% |
| Break-even win rate | (stop + costs) ÷ (stop + target) | 10.5 ÷ 30 = 35% |
| Average result | win rate × gain − loss rate × loss − costs | 0.40 × 20 − 0.60 × 10 − 0.5 = +1.50 |
| Is a forecast honest? | Brier score: average of (stated chance − result)² | Always saying 50% scores 0.25. Lower is better |

**Ounces per lot:** 100 is only an example. Check your broker’s contract page.

**GC futures:** one GC contract is 100 ounces and one MGC contract is 10 ounces. Both move in steps of 0.10 dollars per ounce, so one step is worth 10 dollars on GC and 1 dollar on MGC.

The volatility and direction model formulas are on page 7 of [Gold Probability Models](../guides/7-gold-probability-models.pdf). You do not need them for this course.
