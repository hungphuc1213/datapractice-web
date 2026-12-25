# Cost, BOM and yield

A bicycle should cost 2.7 million VND to make, but in June it cost 2.95 million. Purchasing says the workshop wastes material. The workshop says purchasing pays too much. Ten minutes of analysis show who is right, and usually each side has a share in it.

In this lesson you learn to calculate the material for an order, allow for losses so that you can deliver in full, and split a cost difference into a part caused by price and a part caused by usage.

## Calculate material from the BOM

A **BOM** (bill of materials) lists what is needed to make a product. It usually has several levels.

![BOM explosion over two levels](/lessons/mfg-cost-yield/bom.svg)

| Product | Component | Quantity |
|---|---|---|
| Bicycle | Frame | 1 |
| Bicycle | Wheel | 2 |
| Wheel | Rim | 1 |
| Wheel | Spoke | 32 |

To find out how many spokes 500 bicycles need, go through the levels and multiply: 500 bicycles × 2 wheels × 32 spokes = 32,000 spokes. Forget the 2 for the wheels and the line runs out of spokes halfway through.

In SQL each level is one join. If you do not know the number of levels in advance, use a recursive query.

```sql
SELECT c.component, SUM(o.qty * w.quantity * c.quantity) AS needed
FROM orders o
JOIN bom w ON w.parent = o.product      -- bicycle to wheel
JOIN bom c ON c.parent = w.component    -- wheel to spoke and rim
GROUP BY c.component;
```

## Allow for losses

**Yield** is the share of started units that turn out good.

```formula
Yield = good units ÷ units started
Units to start = units needed ÷ yield (rounded up)
```

Suppose you need 1,000 good frames and the yield is 92%. Many people add 8% and make 1,080 frames, but 1,080 × 0.92 gives only 994, still six short. The right way is to divide: 1,000 / 0.92 = 1,086.96, rounded up to 1,087 frames.

If the product goes through several steps, multiply the yields first. With two steps at 95% and 98%, the combined yield is 0.931, so you need to start 1,075 frames.

## Is the difference caused by price or usage?

![Price and usage variance](/lessons/mfg-cost-yield/variance.svg)

```formula
Price variance = (actual price − standard price) × actual quantity
Usage variance = (actual quantity − standard quantity) × standard price
```

A positive result means it cost more than expected. The standard quantity is based on the units actually made, not on the plan.

Take the aluminium for 1,000 frames. By the standard, each frame uses 3.0 kg at 90,000 VND per kg, 270 million in total. In reality the workshop used 3,200 kg at 95,000 VND, or 304 million, which is 34 million more.

The price part is (95,000 − 90,000) × 3,200 = 16 million and belongs to purchasing. The usage part is (3,200 − 3,000) × 90,000 = 18 million and belongs to the workshop. Together they make exactly 34 million, so both sides were partly right.

The two parts are sometimes connected. Purchasing may choose a cheaper tube and save 10 million, but the tube bends easily, so the workshop scraps more and spends another 25 million. If you only look at one side, you praise a decision that cost the company 15 million.

## What does scrap cost?

A scrapped unit carries all the work already put into it, so the later a defect is found, the more it costs:

| Scrapped after | Material | Work so far | Loss per frame |
|---|---|---|---|
| Cutting | 270,000 | 30,000 | 300,000 |
| Welding | 270,000 | 130,000 | 400,000 |
| Painting | 300,000 | 220,000 | 520,000 |

So inspect just before expensive steps such as painting, rather than only at the end of the line.

> [!TRY]
>
> This month the workshop made 800 frames. By the standard each uses 0.5 kg of paint at 40,000 VND per kg. In reality it used 420 kg at 38,000 VND. Calculate the difference caused by price, by usage and in total.

> [!ANSWER]
>
> The standard quantity is 800 × 0.5 = 400 kg.
>
> The price part is (38,000 − 40,000) × 420 = −840,000 VND, a saving. The usage part is (420 − 400) × 40,000 = 800,000 VND, an extra cost. The total is −40,000 VND.
>
> The total is close to zero, so it looks as if nothing happened, but two changes are hiding each other. Perhaps the cheaper paint covers less well, so the workshop needs more of it.

## In short

To calculate material, multiply through the levels of the BOM. To deliver in full, divide the quantity you need by the yield and round up. When cost differs from the standard, split it into price and usage, then check that the two parts add up to the total.
