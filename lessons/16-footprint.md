<!-- Built from content/course.json. Edit that file, then run scripts/build.py. -->
# Where inside the candle did they fight?

**Lesson 16 of 24 · Day 4: Order flow · Reading a footprint**

A footprint shows trades at each price inside a candle. The left number is selling at the bid. The right number is buying at the ask. Compare diagonally: each ask with the bid one tick lower. If one side is three times the other, it is called an imbalance.

> **How sure is this?** A trader’s method. A useful way to read charts, not a law.

![A six-row footprint with one diagonal comparison and three stacked imbalances.](../diagrams/16-footprint.svg)

## How to read it

| What you see | What it may mean | Limit |
|---|---|---|
| Three imbalances in a row | A strong push | Common during news |
| Big numbers, price stops | Absorption | The defender can leave |
| Numbers shrink at the high | Buyers are running out | Quiet hours look the same |

- **Confirmed when:** The next bars hold beyond the stacked prices.
- **Wrong when:** Price closes back through the stack.

## Example

Ask 45 against bid 14 one tick lower: 45 ÷ 14 = 3.2, a buy imbalance. Ask 30 against bid 18: 1.7, no imbalance.

## Common mistake

Comparing numbers straight across instead of diagonally.

## Your 10-minute task

Read five footprint bars. Mark each imbalance and write who controlled the bar.

## New words

- **Cell:** Sells at bid × buys at ask, at one price
- **Imbalance:** One side at least 3 times the other, diagonally
- **Unfinished auction:** Both sides still traded at the very high or low

## Check yourself

Ask is 118. The bid on the same row is 31, and one tick lower it is 28. Which do you compare?

A. 118 with 31  
B. 118 with 28  

<details><summary>Show the answer</summary>

**B. 118 with 28.** Compare diagonally: 118 ÷ 28 = 4.2, so it is a buy imbalance.

</details>

---

From: [Order Flow Guide](../guides/5-order-flow-guide.pdf), page 2; [Order Flow Reading Guide](../guides/4-order-flow-reading-guide.pdf), page 3

[← Delta and CVD](15-delta-cvd.md) · [Reading a Bookmap screen →](17-heatmap.md)
