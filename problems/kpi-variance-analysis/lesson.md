# Explaining KPI Changes

"Revenue is down 8%" is where the analyst's work starts, not where it ends. Management wants to know **why** it moved, **whether it is real**, and **what to do**. This topic gives you a repeatable method: pick the right reference, rule out data problems, decompose the KPI, check the mix, drill down by impact, and tell the story in three sentences.

## 1. Compared with what?

A number only "moves" relative to a reference, and each reference answers a different question:

| Reference | Question | Formula |
|---|---|---|
| Target | Are we on plan? | (actual − target) / target |
| Previous period (MoM, WoW) | What changed recently? | (this − previous) / previous |
| Same period last year (YoY) | Are we growing, seasonality removed? | (this − last year) / last year |
| Forecast / expected | Is this surprising? | (actual − expected) / expected |

Always divide the gap by the **reference** value, and say which reference you use. Revenue can be +5% vs target and −3% vs last month at the same time; both are true and both need explaining.

In SQL, compute "previous period" with a window function partitioned by the segment, **before** filtering to the period you report:

```sql
WITH m AS (
  SELECT region, month, revenue,
         LAG(revenue) OVER (PARTITION BY region ORDER BY month) AS prev_revenue
  FROM monthly_revenue
)
SELECT region, revenue,
       ROUND((revenue - prev_revenue) * 100.0 / NULLIF(prev_revenue, 0), 2) AS mom_pct
FROM m
WHERE month = (SELECT MAX(month) FROM monthly_revenue);
```

Filtering first would remove the previous month and make `LAG` return NULL.

## 2. Is the change real? Check before explaining

Many "drops" are not business changes. Rule these out first:

- **Incomplete period**: today, this week or this month is not over yet.
- **Data pipeline issues**: missing events from one app version, a delayed table load, duplicated rows.
- **Definition changes**: a filter or metric version changed (check the metric dictionary).
- **Calendar effects**: number of weekends, public holidays, Tết moving between January and February, payday.
- **Normal noise**: is the change outside the usual week-to-week range?

## 3. Decompose: volume × rate

Most KPIs are products: Revenue = Orders × AOV; Orders = Sessions × Conversion. The total change splits **exactly** into two effects:

![Volume vs rate decomposition](/lessons/kpi-variance-analysis/volume-rate.svg)

- **Volume effect** = (orders − previous orders) × previous AOV
- **AOV (rate) effect** = (AOV − previous AOV) × current orders

**Worked example.**

| Month | Orders | AOV | Revenue |
|---|---|---|---|
| May | 10,000 | 300,000 | 3.00B |
| June | 9,000 | 310,000 | 2.79B |

- Change = −210M.
- Volume effect = (9,000 − 10,000) × 300,000 = **−300M**.
- AOV effect = (310,000 − 300,000) × 9,000 = **+90M**.
- Check: −300M + 90M = −210M.

The story is now precise: fewer orders cost 300M, partly offset by a higher basket. Each effect points to a different team: volume to marketing and product, AOV to merchandising and pricing.

For three factors (Sessions × CR × AOV), apply the same logic step by step, or use log changes: the % change of a product ≈ the sum of the % changes of its factors when changes are small.

## 4. Mix effect (Simpson's paradox)

An overall rate can fall while **every** segment improves, because the **mix** shifted toward a segment with a lower rate.

![Mix effect (Simpson's paradox)](/lessons/kpi-variance-analysis/simpson.svg)

| Week | Device | Sessions | Share | Orders | CR |
|---|---|---|---|---|---|
| W1 | Desktop | 40,000 | 40% | 2,000 | 5.00% |
| W1 | Mobile | 60,000 | 60% | 1,200 | 2.00% |
| W1 | **All** | 100,000 | 100% | 3,200 | **3.20%** |
| W2 | Desktop | 30,000 | 25% | 1,560 | 5.20% |
| W2 | Mobile | 90,000 | 75% | 1,890 | 2.10% |
| W2 | **All** | 120,000 | 100% | 3,450 | **2.88%** |

Both desktop and mobile conversion went **up**, yet total conversion went **down**, because a mobile campaign raised the mobile share from 60% to 75%. Concluding "conversion got worse, fix the checkout" would be wrong.

Rule: before blaming performance, always show **segment rates and segment shares** side by side.

## 5. Driver tree and drill-down

Draw the KPI at the top and its components below, then walk down the branch that moved most:

```
Revenue (−8%)
├── Sessions (−1%)
├── Conversion rate (−7%)
│   ├── Desktop (+0.2 pt)
│   └── Mobile (−1.1 pt)  ← Android app 5.3 (−2.4 pt) ← payment step errors
└── AOV (0%)
```

When you compare two periods across dimensions (region, channel, category, platform):

- Rank by **absolute** impact, not by %: −60% on a tiny segment matters less than −10% on the largest one.
- Check whether several top rows are the **same problem** seen through different dimensions (e.g. "Android" and "South region" may both be the app release that most Southern users installed).
- Stop drilling when the segment is actionable (one release, one bank, one campaign).

## 6. Explaining it to your manager

Use three sentences: **what** happened (with the number and reference), **why** (the main driver, quantified), **what next** (action, owner, expected effect).

> *June revenue fell 8% vs May (−210M). Fewer orders explain −300M, mostly Android users in the South after the app 5.3 payment bug on 12 June; higher AOV offset +90M. Engineering shipped the fix on 20 June and Payments added an alert; we expect order volume to recover in July.*

Avoid listing every chart you made. Lead with the conclusion, then the evidence.

## 7. Common mistakes

- Explaining a drop that is really an incomplete period or a pipeline issue.
- Reporting % change without the reference or the absolute amount.
- Blaming performance when the change is a mix shift.
- Ranking drill-down results by % change.
- Stopping at "conversion dropped" without finding an actionable segment.

## Key takeaways

- State the reference: target, previous period, last year or forecast; divide by the reference.
- Rule out incomplete periods, data issues, definition changes and calendar effects first.
- Decompose products into volume and rate effects; the effects add up exactly.
- Check segment shares before blaming segment performance (mix effect).
- Drill down by absolute impact to an actionable segment, and tell it in three sentences.
