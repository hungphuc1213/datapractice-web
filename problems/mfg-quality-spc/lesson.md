# Quality and SPC

The quality report at Kova Works lists 38 types of defects. The team works on all of them at once, a little each week, and nothing improves. Then someone sorts the list and finds that just three types cause 83% of the cases.

This lesson shows you how to choose which defects to fix first, measure how often things are right the first time, use a control chart to see when a process really has a problem, and check whether the process can meet the customer's requirements.

## Choose what to fix first

A **Pareto** analysis is very simple: sort the causes from large to small and add up their shares.

![Pareto chart of defects](/lessons/mfg-quality-spc/pareto.svg)

| Defect | Count | Share | Cumulative |
|---|---|---|---|
| Scratched paint | 90 | 45% | 45% |
| Loose bolt | 46 | 23% | 68% |
| Crooked wheel | 30 | 15% | 83% |
| Wrong label | 20 | 10% | 93% |
| Other | 14 | 7% | 100% |

Besides the count, rank once more by cost. Scratched paint occurs 90 times and polishing costs 20,000 VND each, 1.8 million in total. Cracked frames occur only 6 times and hide in the "Other" group, but each costs 1.5 million, 9 million in total. Defects that affect safety always come first, however often they occur.

## How many units are right the first time?

```formula
First-pass yield (FPY) = units right without rework ÷ units started
Rolled throughput yield (RTY) = FPY of step 1 × FPY of step 2 × …
```

Suppose welding reaches 95%, painting 98% and assembly 90%. Each step sounds fine, but multiplied they give 0.95 × 0.98 × 0.90 = 83.8%. Out of 100 bicycles, 16 need rework somewhere. The final inspection still reports 99%, because by then they have been repaired. The rework costs time and money and appears in no report.

To compare products of different complexity, use **DPMO**, the number of defects per million opportunities:

```formula
DPMO = defects ÷ (units × opportunities per unit) × 1,000,000
```

For example, 1,200 bicycles have 36 defects, with 5 checkpoints each. DPMO is 36 / 6,000 × 1,000,000 = 6,000.

## Which variation is normal?

Every process varies a little. A **control chart** helps you tell normal variation from a sign that something has happened.

![Control chart with two kinds of signal](/lessons/mfg-quality-spc/control.svg)

```formula
Limits = mean ± 3 × standard deviation (from a stable period)
```

Take a tube with an average length of 50.0 mm and a standard deviation of 0.2 mm; the control limits are 49.4 to 50.6 mm. A tube of 50.3 mm is inside, so let the machine run; adjusting it now would only add variation. A tube of 50.7 mm is outside, so stop and look for the cause. And if eight tubes in a row are longer than 50.0 mm, the process has probably shifted, even though each tube is within the limits.

Calculate the limits from a period known to be stable. If you include the unusual values, the standard deviation grows, the limits widen, and those very values look normal.

## Stable does not mean good enough

Control limits come from the process and show what it is able to do. Specification limits come from the customer. A process can be perfectly stable and still produce defects every day. **Cpk** compares the two:

```formula
Cpk = smaller of (upper spec − mean) ÷ 3σ and (mean − lower spec) ÷ 3σ
```

Suppose the customer requires 49.0 to 51.0 mm, and the process has an average of 50.4 and a standard deviation of 0.2. The upper side is (51.0 − 50.4) / 0.6 = 1.00 and the lower side (50.4 − 49.0) / 0.6 = 2.33. Cpk is the smaller one, 1.00, below the usual target of 1.33. The variation is actually not bad; the process is just off centre. Bring the average back to 50.0 and both sides reach 1.67 without a new machine.

```python
ref = df[df["day"] <= 20]["length_mm"]           # stable reference period
mean, sd = ref.mean(), ref.std(ddof=1)
df["signal"] = (df["length_mm"] > mean + 3*sd) | (df["length_mm"] < mean - 3*sd)
cpk = min(51.0 - mean, mean - 49.0) / (3 * sd)
```

> [!TRY]
>
> A process has an average of 20.0 and a standard deviation of 0.1, and the customer requires 19.4 to 20.6. Today's measurements are 20.1, 19.8 and 20.35. Calculate the control limits and Cpk. Which value needs action, and is the customer affected?

> [!ANSWER]
>
> The control limits are 19.7 to 20.3, so 20.35 is outside and its cause has to be found. Cpk = 0.6 / 0.3 = 2.0, which is very good.
>
> 20.35 is still within the customer's requirements, so the product can be delivered. Something in the process has changed, though, and the control chart tells you before the customer has a problem.

## In short

Rank defects by both count and cost, and put safety first. Multiply the yields of the steps to see the rework that final inspection misses. When measurements stay within the limits without an unusual pattern, leave the process alone. Finally, use Cpk to see whether the process can meet the customer's requirements.
