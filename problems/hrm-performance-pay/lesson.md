# Performance and pay

"In our company, men are paid 25% more than women." The number is right, but it does not explain anything yet. People may be paid differently for the same job, or they may be doing different jobs. The two situations call for very different decisions.

This lesson helps you judge whether a salary is high or low, analyse a pay gap properly, compare ratings between teams, and propose pay rises on solid ground.

## Pay bands and compa-ratio

Each level usually has a pay band with a minimum, a midpoint and a maximum. The midpoint is what the market pays someone who is fully competent in the job.

![Salary ranges and compa-ratio](/lessons/hrm-performance-pay/range.svg)

```formula
Compa-ratio = salary ÷ midpoint of the range
Range position = (salary − minimum) ÷ (maximum − minimum)
```

Look at two employees who both earn 27 million VND:

| | Level | Range (million) | Compa-ratio | Position |
|---|---|---|---|---|
| Nam | Analyst | 20 to 30, midpoint 25 | 27 / 25 = 1.08 | 70% |
| Vy | Senior | 28 to 42, midpoint 35 | 27 / 35 = 0.77 | below the minimum |

The salary is the same, but the situations are opposite. Nam is in the upper part of the band, while Vy is below even the minimum for a Senior and could easily be hired away. That is why you compare a salary with the band of the position rather than comparing two people directly.

| Compa-ratio | Usual reading |
|---|---|
| Below 0.80 | Clearly underpaid, risk of leaving |
| 0.80 to 1.20 | Normal, depending on experience |
| Above 1.20 | Little room for a raise, think about a promotion |

## The pay gap

![Unadjusted and adjusted pay gap](/lessons/hrm-performance-pay/gap.svg)

```formula
Gap = (average of men − average of women) ÷ average of men
```

There are two ways to calculate it, and each answers a different question. The **unadjusted** gap compares the average of all men with the average of all women and shows who holds the well-paid positions. The **adjusted** gap compares people at the same level and in the same job, and shows whether equal work is paid equally.

Take this company:

| Level | Women | Average | Men | Average |
|---|---|---|---|---|
| Junior | 80 | 20 m | 40 | 20 m |
| Senior | 20 | 40 m | 60 | 40 m |
| All | 100 | 24 m | 100 | 32 m |

Overall the gap is (32 − 24) / 32 = 25%. Within each level it is 0. So nobody is paid less for the same job, but only 20 of the 80 seniors are women. What needs a closer look is how promotions happen.

Always present both numbers. If you only show an adjusted gap of 0, readers will believe that everything is fine.

## Compare ratings between teams

Some managers give almost everyone a 5, others give a 3 for the same quality of work. If bonuses follow the rating, the strict manager's team loses out. One solution is to compare each person with the average of their own team:

| | Rating | Team average | Difference |
|---|---|---|---|
| Tu (team A) | 4.5 | 4.7 | −0.2 |
| Mai (team B) | 3.8 | 3.1 | +0.7 |

By rating alone Tu is ahead of Mai. Compared with their own teams, Mai stands out far more. The number is not enough for a decision, but it is a good starting point for the meeting in which managers agree on how they rate, usually called calibration.

## Propose pay rises

Many companies combine performance with the current position in the pay band:

| | Compa below 0.90 | 0.90 to 1.10 | Above 1.10 |
|---|---|---|---|
| Strong | 10% | 7% | 4% |
| Good | 7% | 4% | 2% |
| Weak | 0% | 0% | 0% |

Two people with the same performance can receive different rises. Those far below the midpoint get more, so salaries gradually become balanced.

```python
df["compa"] = df["salary"] / df["midpoint"]
gap = df.pivot_table(index="level", columns="gender", values="salary", aggfunc="mean")
gap["gap_pct"] = (gap["M"] - gap["F"]) / gap["M"] * 100
```

Salary data is very sensitive. Work with employee IDs instead of names, do not publish averages for groups of fewer than 5 people, and do not send files by e-mail.

> [!TRY]
>
> Junior has 50 women and 50 men, all averaging 18 million. Senior has 30 women averaging 36 million and 70 men averaging 40 million. Calculate the pay gap at each level and for the whole company.

> [!ANSWER]
>
> There is no gap among Juniors. Among Seniors it is (40 − 36) / 40 = 10%.
>
> For the whole company, women average (50 × 18 + 30 × 36) / 80 = 24.75 million and men (50 × 18 + 70 × 40) / 120 = 30.83 million. The gap is 19.7%.
>
> So there are two issues: a real gap of 10% among seniors, and few women at senior level. Before concluding, check the experience and job families of the seniors.

## In short

To know whether a salary is high or low, compare it with the band of the position. For a pay gap, give both the overall figure and the figure within the same level. Ratings only mean something next to the average of the same team. And always protect individual salary information.
