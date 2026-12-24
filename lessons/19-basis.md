<!-- Built from content/course.json. Edit that file, then run scripts/build.py. -->
# How do I move a futures level to my chart?

**Lesson 19 of 24 · Day 5: Bookmap and volume · From GC to your XAUUSD chart**

Take the gap between GC and spot right now. This is the basis. Subtract it from the GC level to get your XAUUSD level. Measure it again every session, because it shrinks as the contract gets close to expiry and jumps when traders move to the next contract.

> **How sure is this?** Mostly fact. Well documented or simple arithmetic.

![GC minus spot gives the basis; a GC wall minus the basis gives the spot level.](../diagrams/19-basis.svg)

## How to read it

| What you see | What it may mean | Limit |
|---|---|---|
| Basis measured minutes ago | Usually cents of error | Based on a small test |
| Basis from yesterday | Often dollars of error | Do not reuse it |
| Contract roll | The basis jumps | Measure again after it |

- **Confirmed when:** Both prices were taken in the same minute.
- **Wrong when:** You used an old basis or the wrong contract month.

## Example

GC 3,610.7 − spot 3,594.5 = 16.2. A GC wall at 3,625.0 becomes 3,625.0 − 16.2 = 3,608.8 on spot.

## Common mistake

Drawing one exact line. Draw a small zone around it.

## Your 10-minute task

Measure the basis at the same time on three days. Write how much it changed.

## New words

- **Basis:** Futures price minus spot price
- **Contract roll:** Moving to the next expiry month
- **Arbitrage:** Trading that keeps two prices close together

## Check yourself

GC is 4,120, spot is 4,105, and a wall is at 4,130 on GC. Where is it on spot?

A. 4,130  
B. 4,145  
C. 4,115  

<details><summary>Show the answer</summary>

**C. 4,115.** Basis = 15. 4,130 − 15 = 4,115.

</details>

---

From: [Bookmap Liquidity and Accuracy](../guides/6-bookmap-liquidity-and-accuracy.pdf), page 3; [Bookmap Liquidity and Accuracy](../guides/6-bookmap-liquidity-and-accuracy.pdf), page 4

[← Walls: held, absorbed, broken, swept](18-walls-four-outcomes.md) · [Volume profile →](20-volume-profile.md)
