# Marketing experiments

After two days of testing, version B of a product page converts 18% better. The team moves every customer to B, and a month later sales are the same as before. Nobody cheated; they just stopped the test at a lucky moment.

This lesson walks through a complete A/B test: planning it, calculating how many customers you need, checking the split, reading the result and deciding whether to roll out.

## Plan before you start

| Element | Example |
|---|---|
| Hypothesis | Customer photos make buyers more confident |
| Unit | One customer, always in the same group |
| Primary metric | Orders / visitors |
| Guardrail | Refund rate must not rise |
| Size and duration | 6,200 per group, at least 14 days |

Only one main metric should decide the outcome. If you look at twenty metrics at once, one of them will almost certainly look different by chance. A **guardrail** is a metric you do not want to damage, even if the main one improves.

Run the test for whole weeks, because people shop very differently on Sunday and on Tuesday. In 14 days every weekday appears exactly twice.

## How many customers do you need?

The smaller the difference you want to detect, the more customers you need. There is a handy approximation for 95% confidence and an 80% chance of detection:

```formula
Visitors per group ≈ 16 × p × (1 − p) ÷ d²
```

Here `p` is the current conversion rate and `d` is the smallest difference you care about.

To detect an increase from 4% to 5%, you need 16 × 0.04 × 0.96 / 0.0001 = 6,144 customers per group. To detect half of that, from 4.0% to 4.5%, you need four times as many: 24,576 per group. Small shops should therefore test big changes. For something like a button colour, they will never have enough customers to conclude anything.

## Check the split

You planned to split customers evenly, but got 10,000 in A and 10,600 in B. Is that chance or a fault? This check is called **SRM** (sample ratio mismatch).

```formula
z = (visitors in B − expected) ÷ √(total × 0.25)
```

There are 20,600 customers in total, so each group should have 10,300. That gives z = 300 / √5,150 = 4.2. Above 3, chance is no longer a reasonable explanation. Perhaps version A loads slowly and some customers leave before they are counted. In that case fix the fault and run the test again, because the current result cannot be trusted.

## Read the result

Suppose A has 400 orders from 10,000 customers (4.0%) and B has 460 from 10,000 (4.6%). The difference is 0.6 percentage points. To see how certain that is, calculate the standard error:

```python
import numpy as np

p = (400 + 460) / 20_000
se = np.sqrt(p * (1 - p) * (1/10_000 + 1/10_000))
z = (460/10_000 - 400/10_000) / se      # 2.09
```

The standard error is 0.29 points and z is 2.1, above the 1.96 needed for 95% confidence. The confidence interval is 0.6 ± 1.96 × 0.29, or roughly 0.0 to 1.2 points. B is probably better, but the true gain could be close to zero. In your report, give this interval rather than just writing "B wins".

![Three confidence intervals](/lessons/mkt-experiments/intervals.svg)

| Result | What you say |
|---|---|
| Interval completely above 0 | B is better, by between x and y |
| Interval contains 0 | Not proven. This is not proof of "no effect" |
| Guardrail damaged | Do not launch, whatever the primary metric says |

> [!WARNING] Do not stop early because the result looks good
>
> If you check every day and stop the first time you see a difference, you will often find a "winner" even when A and B are identical. Fix the end date at the start and stick to it.

> [!TRY]
>
> After 14 days, A converts at 3.0% and B at 3.3%, with a confidence interval from −0.1 to +0.7 points. The refund rate is 4% for A and 7% for B. The product manager writes: "B is 10% better, let's ship it." What do you answer?

> [!ANSWER]
>
> Do not ship it yet. The confidence interval contains 0, so the gain is not proven, and the refund rate rising from 4% to 7% is a bad sign.
>
> Even if the gain were real, the orders B keeps are 3.3% × 93% = 3.07%, against 3.0% × 96% = 2.88% for A. The gain shrinks to 6.6%, before the cost of handling refunds. Find out why customers return their orders first.

## In short

Fix the main metric, the number of customers and the end date before you start, and check the split before you read the result. Report the confidence interval as well. A result that is not statistically significant only means you do not have enough evidence yet; the two versions may still be different.
