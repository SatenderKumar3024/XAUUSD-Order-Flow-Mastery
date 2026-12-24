<!-- Built from content/course.json. Edit that file, then run scripts/build.py. -->
# Which gold price am I looking at?

**Lesson 1 of 24 · Day 1: Build your map · Spot gold and gold futures**

There are two. XAUUSD is spot gold, quoted by your broker in dollars per ounce. GC is gold futures, traded on COMEX in New York. They move together, but the numbers are different. Order-flow tools need GC, because spot gold has no single central order book.

> **How sure is this?** Mostly fact. Well documented or simple arithmetic.

![GC futures and spot gold are linked by a gap called the basis; order-flow tools read GC and your chart shows spot.](../diagrams/01-two-gold-prices.svg)

## How to read it

| What you see | What it may mean | Limit |
|---|---|---|
| XAUUSD on your broker | The spot price, plus your broker’s spread | Each broker differs slightly |
| GC on COMEX | Real trades and real waiting orders | Only shows that one market |
| GC a few dollars above spot | Normal. This gap is called the basis | It changes every day |

- **Confirmed when:** You can name the market, the feed and the contract on your screen.
- **Wrong when:** You compare a GC level with an XAUUSD chart without converting it.

## Example

On 22 December 2026 the guide measured GC at 3,610.7 and spot at 3,594.5. The gap was 16.2 dollars.

## Common mistake

Thinking your broker’s volume is the whole gold market. It is only that broker.

## Your 10-minute task

Open XAUUSD and GC side by side. Write both prices at the same minute and subtract.

## New words

- **Spot:** Gold priced for near-immediate delivery
- **Futures:** A contract to buy or sell gold on a later date
- **Feed:** The source your chart gets its prices from

## Check yourself

Why do order-flow tools use GC and not spot gold?

A. Spot gold has no single central order book  
B. GC never closes  
C. GC is always cheaper  

<details><summary>Show the answer</summary>

**A. Spot gold has no single central order book.** Spot gold is traded privately between dealers and brokers. GC has one exchange book that everyone can see.

</details>

---

From: [Bookmap Liquidity and Accuracy](../guides/6-bookmap-liquidity-and-accuracy.pdf), page 3; [Order Flow Reading Guide](../guides/4-order-flow-reading-guide.pdf), page 4

[← All lessons](../README.md#the-lessons) · [Month, week and day levels →](02-top-down-map.md)
