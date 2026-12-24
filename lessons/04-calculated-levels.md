<!-- Built from content/course.json. Edit that file, then run scripts/build.py. -->
# Which levels come from a formula?

**Lesson 4 of 24 · Day 1: Build your map · Midpoint, pivot, VWAP and round numbers**

Some levels are calculated. The midpoint is halfway between a high and a low. The daily pivot is the average of yesterday’s high, low and close. VWAP is the average price weighted by volume. The formulas are facts. Whether price reacts there is something to test.

> **How sure is this?** Mostly fact. Well documented or simple arithmetic.

![Yesterday’s candle with its midpoint, pivot, first resistance and first support.](../diagrams/04-calculated-levels.svg)

## How to read it

| What you see | What it may mean | Limit |
|---|---|---|
| Price above VWAP | Buyers are ahead so far today | A flat VWAP says little |
| Pivot near another level | Two reasons to watch one area | Still not a signal |
| Round number, such as 4,100 | Orders tend to gather | The exact turn is rarely on the number |

- **Confirmed when:** You used the same feed and the same day start for every input.
- **Wrong when:** Two platforms show different values and you do not know why.

## Example

High 2,040, low 2,000, close 2,030. Midpoint 2,020. Pivot 2,023.33. First resistance 2,046.67.

## Common mistake

Counting five lines at one price as five separate reasons. They often use the same highs and lows.

## Your 10-minute task

Work out yesterday’s midpoint and pivot by hand. Check them with the levels calculator.

## New words

- **Pivot:** (high + low + close) ÷ 3
- **VWAP:** Volume-weighted average price
- **Confluence:** Several levels close together

## Check yourself

High 2,040 and low 2,000. What is the midpoint?

A. 2,023.33  
B. 2,030  
C. 2,020  

<details><summary>Show the answer</summary>

**C. 2,020.** (2,040 + 2,000) ÷ 2 = 2,020. The pivot also uses the close.

</details>

---

From: [Multi-Timeframe Key Levels](../guides/1-multi-timeframe-key-levels.pdf), page 2; [Multi-Timeframe Key Levels](../guides/1-multi-timeframe-key-levels.pdf), page 3; [Advanced Liquidity Masterclass](../guides/3-advanced-liquidity-masterclass.pdf), page 2

[← Session and swing levels](03-session-and-swing-levels.md) · [Trend structure →](05-trend-structure.md)
