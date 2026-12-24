<!-- Built from content/course.json. Edit that file, then run scripts/build.py. -->
# Which side is attacking now?

**Lesson 15 of 24 · Day 4: Order flow · Delta and CVD**

Delta is market buying minus market selling in one bar. CVD adds every bar’s delta into a running total. Read the slope of CVD, not its number. When price makes a new high but CVD does not, buyers may be tiring. That is a warning, never a signal on its own.

> **How sure is this?** Mostly fact. Well documented or simple arithmetic.

![Six delta bars and the running CVD total beneath them.](../diagrams/15-delta-cvd.svg)

## How to read it

| What you see | What it may mean | Limit |
|---|---|---|
| Price up, CVD up | Buyers are working | It can stop at a level |
| Price higher, CVD lower | Buyers are weakening | Repeats often in strong trends |
| CVD up, price stuck | Sellers are absorbing | Buyers may still win |

- **Confirmed when:** Price turns at a marked level after the divergence.
- **Wrong when:** Price keeps closing in the old direction.

## Example

180 contracts bought at the ask and 120 sold at the bid: delta is +60 and volume is 300.

## Common mistake

Believing that positive delta means price must rise.

## Your 10-minute task

Pause a replay. Say the slope of CVD out loud, then look at price. Repeat ten times.

## New words

- **Delta:** Buys at the ask minus sells at the bid
- **CVD:** Cumulative volume delta
- **Divergence:** Price and CVD disagree

## Check yourself

320 bought at the ask, 210 sold at the bid. What is delta?

A. +530  
B. +110  
C. −110  

<details><summary>Show the answer</summary>

**B. +110.** 320 − 210 = +110. The total volume is 530.

</details>

---

From: [Order Flow Guide](../guides/5-order-flow-guide.pdf), page 1; [Order Flow Reading Guide](../guides/4-order-flow-reading-guide.pdf), page 2

[← Volume: effort against result](14-volume-effort.md) · [Reading a footprint →](16-footprint.md)
