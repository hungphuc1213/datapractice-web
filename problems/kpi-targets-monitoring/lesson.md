# Setting Targets & Monitoring KPIs

A KPI without a target cannot be judged, and a KPI nobody watches cannot trigger action. This last topic turns KPIs into a management system: how to set targets that are ambitious but credible, how to spread them across months, how to detect problems early with alerts, and how to present everything on one scorecard.

## 1. Methods for setting a target

| Method | How it works | Use when | Watch out for |
|---|---|---|---|
| **Historical trend** | Last year's value × (1 + expected growth) | The business is stable | Last year may include one-off events |
| **Seasonality-adjusted** | Annual target split by last year's monthly shares | Strong seasonal patterns (Tết, 11.11, back to school) | Moving holidays (Tết in Jan vs Feb) |
| **Benchmark** | Industry or competitor reference | Comparable references exist | Different definitions behind the benchmark |
| **Bottom-up** | Built from capacity and plans: stores × sales per store, reps × deals per rep | Operations-driven KPIs | Optimistic plans add up to an unrealistic total |
| **Top-down** | Set by strategy or investors | Company-level goals | Must be checked against bottom-up feasibility |

In practice, targets are negotiated: top-down ambition meets bottom-up feasibility, and the gap is closed with explicit initiatives.

### What makes a good target

- **Ambitious but achievable**: a stretch that is reached perhaps 60-70% of the time keeps teams motivated. A target always beaten is too easy; a target never reached is ignored.
- **Agreed with the owner**: the person accountable must accept it.
- **Fixed for the period**: changing the target mid-quarter destroys its meaning. Re-forecast separately if needed.
- **Defined on the same metric version** as the actuals (metric dictionary).

## 2. Seasonal monthly targets

Do not divide an annual target by 12 when sales are seasonal. Use each month's **share of last year's total**:

![Seasonal monthly targets](/lessons/kpi-targets-monitoring/seasonal-targets.svg)

> target(month) = annual target × last year's sales(month) / last year's total sales

**Worked example.** Annual target 120B VND. Last year December was 15% of annual sales → December target = 120B × 0.15 = **18B**, not 10B.

Round only at the **end**, and check that the monthly targets still add up to the annual target. If a holiday moves (Tết in late January this year, mid-February last year), adjust the shares of the two months by hand.

## 3. Thresholds and status rules

A scorecard needs rules that turn a number into a status, decided **before** the numbers come in:

| Status | Rule (example for a "higher is better" KPI) |
|---|---|
| On track (green) | actual ≥ 100% of target |
| At risk (amber) | 95% ≤ actual < 100% of target |
| Off track (red) | actual < 95% of target |

For a "lower is better" KPI (churn, cost, delivery time) the rules flip. For cumulative KPIs in the middle of a period, compare **actual to date** with the **target to date** (pro-rated, ideally by seasonality), not with the full-period target.

## 4. Alerting: detecting problems early

Monitoring compares today's value with an **expected** value and flags large deviations.

1. **Baseline**: for example, the average of the **previous 7 days**, excluding today. Including today would let a spike dampen its own baseline. A 7-day window also contains each weekday once, which smooths weekly patterns. For strongly weekly KPIs, compare with the same weekday of previous weeks.
2. **Deviation** = (value − baseline) / baseline.
3. **Threshold**: a fixed band (e.g. ±20%) or a statistical one (e.g. more than 3 standard deviations from the mean of recent days).
4. **Both directions**: a sudden spike can mean double counting, fraud or a tracking bug, not good news.

```sql
SELECT metric, day, value,
       AVG(value) OVER (PARTITION BY metric ORDER BY day
                        ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS baseline
FROM daily_kpis;
```

`ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING` takes exactly the 7 previous rows and excludes the current one. Only judge days that have all 7 previous days (otherwise the baseline is based on fewer days).

**Alert fatigue**: too many false alarms and people stop reading alerts. Tune thresholds on historical data, route each alert to an owner, and include enough context (segment, last 7 days) to act without opening a dashboard.

## 5. The KPI scorecard

A one-page table that every stakeholder reads the same way:

![A KPI scorecard](/lessons/kpi-targets-monitoring/scorecard.svg)

| KPI | Formula | Target | Actual | Status | Frequency | Owner |
|---|---|---|---|---|---|---|
| Payment success rate | Successful requests / requests | ≥ 98.5% | 98.7% | On track | Daily | Head of Payments |
| Monthly GMV | Sum of completed order values | 46B | 43.1B (to date 92%) | At risk | Weekly | Head of Commerce |
| D7 retention (new users) | Active on day 7 / cohort | 26% | 23.5% | Off track | Weekly | Head of Product |

Good scorecard practices:

- 8-12 KPIs at most per audience; details live in drill-down dashboards.
- Show the trend (sparkline or last periods) next to the current value.
- Link each KPI to its metric dictionary entry.
- Add a short comment for every amber or red KPI: driver and action.

## 6. Update and review frequency

Match the rhythm to how fast the KPI can change **and** how fast you can act:

| KPI | Changes | Monitor |
|---|---|---|
| Payment success rate, site uptime | Within minutes | Real time / hourly alerts |
| Orders, GMV, conversion | Daily | Daily alert, weekly review |
| Retention, activation | Weekly (cohorts mature) | Weekly |
| LTV / CAC, churn, NPS | Monthly or slower | Monthly / quarterly |

Updating a slow KPI every day creates noise and false alarms; reviewing a fast KPI monthly means problems run for weeks.

## 7. Common mistakes

- Splitting an annual target evenly over seasonal months.
- Choosing status colours after seeing the numbers.
- Comparing month-to-date actuals with the full-month target.
- Alerting only on drops and missing tracking bugs that inflate numbers.
- Including the current day in its own baseline.
- Scorecards with 40 KPIs and no owners.

## Key takeaways

- Choose a target method that fits the KPI; combine top-down ambition with bottom-up feasibility, agree it with the owner and keep it fixed.
- Seasonal targets use last year's monthly shares; round at the end so months add up.
- Define status rules in advance; compare to-date actuals with to-date targets.
- Alert on deviation from a baseline that excludes the current day, in both directions; tune to avoid alert fatigue.
- One scorecard: formula, target, actual, status, frequency, owner; review frequency matches how fast the KPI moves.
