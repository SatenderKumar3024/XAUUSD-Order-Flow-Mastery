<!-- Built from content/course.json. Edit that file, then run scripts/build.py. -->
# What happened when price met the wall?

**Lesson 18 of 24 · Day 5: Bookmap and volume · Walls: held, absorbed, broken, swept**

A wall is an order much larger than its neighbours. Start with five times larger, then test your own number. Four things can happen. It holds. It absorbs a big attack. It breaks. Or price sweeps past and returns. Name the result only after price has moved away.

> **How sure is this?** Not proven. Useful words. Test the results yourself.

![Four small heatmaps: held, absorbed, broken and swept.](../diagrams/18-walls-four-outcomes.svg)

## How to read it

| What you see | What it may mean | Limit |
|---|---|---|
| Wall stays, few trades, price leaves | Held | The next test may be stronger |
| Many big dots, wall stays | Absorbed | Repeated tests can use it up |
| Wall eaten or gone, price stays past | Broken | Needs time beyond, not one tick |
| Quick poke, price returns | Swept | Stops are guessed |

- **Confirmed when:** Price leaves the level after trades hit the wall.
- **Wrong when:** Price trades through the wall and stays there.

## Example

Neighbours are about 25 contracts and one order is 240. 240 ÷ 25 is about 10 times normal.

## Common mistake

Trusting a wall before anything has traded against it. It may be pulled.

## Your 10-minute task

Log ten walls, including the failures. Mark H, A, B or S after price moves away.

## New words

- **Pulled:** Cancelled before price arrives
- **Iceberg:** An order that shows only part of its size
- **Spoofing:** Orders placed with the plan to cancel them

## Check yourself

A wall vanishes just before price reaches it. How should you treat it?

A. As strong support  
B. As not a level  
C. As proof of cheating  

<details><summary>Show the answer</summary>

**B. As not a level.** It never traded, so it tells you nothing about a real defence. You cannot prove why it was removed.

</details>

---

From: [Bookmap Liquidity and Accuracy](../guides/6-bookmap-liquidity-and-accuracy.pdf), page 2; [Order Flow Reading Guide](../guides/4-order-flow-reading-guide.pdf), page 4

[← Reading a Bookmap screen](17-heatmap.md) · [From GC to your XAUUSD chart →](19-basis.md)
