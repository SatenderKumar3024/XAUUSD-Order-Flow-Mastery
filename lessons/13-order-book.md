<!-- Built from content/course.json. Edit that file, then run scripts/build.py. -->
# What actually moves the price?

**Lesson 13 of 24 · Day 4: Order flow · Attackers and defenders**

Every trade has one buyer and one seller. So ask who was in a hurry. Market orders attack: they trade now and pay the spread. Limit orders defend: they wait at a price. Price moves when the defenders at a price are used up or leave.

> **How sure is this?** Mostly fact. Well documented or simple arithmetic.

![An order ladder: sellers wait above, buyers wait below, market orders attack each side.](../diagrams/13-order-book.svg)

## How to read it

| What you see | What it may mean | Limit |
|---|---|---|
| Market buying hits the ask | Aggressive buyers | They may be absorbed |
| Large limit orders below price | Buyers are waiting | They can be cancelled at any time |
| Wide gap between bid and ask | A thin market | Costs are higher |

- **Confirmed when:** Attackers trade and price actually moves.
- **Wrong when:** Attackers trade heavily and price does not move.

## Example

If the best ask has 40 contracts and someone buys 60 at market, the ask is used up and price ticks higher.

## Common mistake

Saying “there were more buyers than sellers”. Traded amounts are always equal.

## Your 10-minute task

Watch a live or replayed order ladder for ten minutes. Say “attack” each time a price level empties.

## New words

- **Bid / ask:** Highest waiting buy price / lowest waiting sell price
- **Spread:** The gap between bid and ask
- **DOM:** Depth of market: orders waiting at each price

## Check yourself

Which order attacks?

A. A market order  
B. A cancelled order  
C. A limit order  

<details><summary>Show the answer</summary>

**A. A market order.** A market order trades immediately against waiting orders.

</details>

---

From: [Order Flow Reading Guide](../guides/4-order-flow-reading-guide.pdf), page 1

[← Gaps, order blocks and other zones](12-price-zones.md) · [Volume: effort against result →](14-volume-effort.md)
