<!-- Built from content/course.json. Edit that file, then run scripts/build.py. -->
# What do the colours and dots mean?

**Lesson 17 of 24 · Day 5: Bookmap and volume · Reading a Bookmap screen**

Bands are orders that are waiting. Dots are trades that happened. A brighter band means a larger order. Green dots are market buys and red dots are market sells. A red band does not mean “sell”. Its position tells you the side: below price are buyers, above price are sellers.

> **How sure is this?** Mostly fact. Well documented or simple arithmetic.

![A drawn heatmap with waiting orders as bands and trades as dots.](../diagrams/17-heatmap.svg)

## How to read it

| What you see | What it may mean | Limit |
|---|---|---|
| Bright band below price | Buyers waiting | They can cancel |
| Big dots, band stays, no movement | The level is working | It can be used up later |
| Dark area | Few orders there | Price can move through fast |

- **Confirmed when:** Trades hit the band and it is still there.
- **Wrong when:** The band disappears before price arrives.

## Example

In the guide’s drawn screen, big red dots hit a bright band at 3,614 and price stops falling. Sellers were absorbed.

## Common mistake

Reading a red band as a sell signal. The colour shows size, not direction.

## Your 10-minute task

On one replay, name five things in order: band, side, size, dots, result.

## New words

- **Heatmap:** Waiting orders shown as colour over time
- **Band / wall:** A large waiting order at one price
- **Bubble / dot:** Trades that filled at that price

## Check yourself

A bright red band sits below the current price. What is it?

A. A stop loss  
B. A sell signal  
C. A large group of waiting buy orders  

<details><summary>Show the answer</summary>

**C. A large group of waiting buy orders.** Below price are buyers. The colour only shows that the order is large. Your colour theme may differ.

</details>

---

From: [Bookmap Liquidity and Accuracy](../guides/6-bookmap-liquidity-and-accuracy.pdf), page 1; [Order Flow Reading Guide](../guides/4-order-flow-reading-guide.pdf), page 4

[← Reading a footprint](16-footprint.md) · [Walls: held, absorbed, broken, swept →](18-walls-four-outcomes.md)
