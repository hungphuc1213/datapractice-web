# Defining Metrics Precisely

Marketing reports a conversion rate of 3.1%; Product reports 7.4% for the same week. Both queries are correct: they simply compute different things under the same name. Arguments like this waste meetings and destroy trust in data. A metric is only useful when everyone computes it the same way, and that requires a written definition precise enough that two analysts would write the same SQL.

## 1. The anatomy of a metric definition

| Part | Question it answers | Example: D7 retention |
|---|---|---|
| Numerator | What do we count? | Users active on day 7 after install |
| Denominator | Out of what population? | Users who installed on that day |
| Unit of analysis (grain) | Count what: users, sessions, orders, devices? | User |
| Time window | Exactly which days? | Day 7 only (not days 1-7) |
| Event definition | What counts as "active"? | At least one session ≥ 10 seconds |
| Filters / exclusions | What is left out? | Test accounts, staff, bots, reinstalls |
| Cohort / attribution date | Which date assigns a record to a period? | Install date (not activity date) |
| Unit and rounding | How is it shown? | %, 1 decimal |

![A complete metric definition](/lessons/kpi-metric-definitions/definition-card.svg)

If any row is left blank, two analysts will fill it differently.

## 2. Same name, different metric

### Conversion per session vs per user

One user visits 4 times and buys once.

| Definition | Numerator | Denominator | Result |
|---|---|---|---|
| Per session | Sessions with a purchase = 1 | Sessions = 4 | 25% |
| Per user | Users who purchased = 1 | Users = 1 | 100% |

Per-session conversion answers "how good is each visit?"; per-user conversion answers "how many people eventually buy?". Both are legitimate; mixing them in one chart is not.

### D7 retention: exact day vs within 7 days

- **Exact (classic)**: active on day 7 itself. Strict, good for comparing cohorts.
- **Within 7 days (rolling)**: active at least once on days 1-7. Much higher, easier to move.

A team that switches from one to the other "improves retention" from 18% to 41% overnight without changing anything.

### Success rate per attempt vs per request

A payment request that fails twice and succeeds on the third attempt:

| Definition | Successes | Total | Rate |
|---|---|---|---|
| Per attempt | 1 | 3 | 33% |
| Per request (retries collapsed) | 1 | 1 | 100% |

Per-attempt rates punish retries twice; per-request rates reflect the customer's experience. Choose deliberately and write it down.

### "Active user"

Opened the app? Logged in? Made a transaction? Watched one minute? Each definition can differ by 2-3×. Pick the one closest to **real value** (a transaction, a completed lesson), not the easiest event to log.

## 3. Cleaning rules are part of the definition

Exclusions often move a KPI by several points:

| Rule | Why |
|---|---|
| Exclude test and internal accounts | QA and staff behave nothing like customers |
| De-duplicate events | Double-fired events inflate counts |
| Collapse retries into one request | Otherwise failures are counted many times |
| Handle refunds, chargebacks, cancellations | Decide whether GMV is gross or net |
| Exclude bots / fraud | Fake traffic distorts conversion |
| Choose the time zone | A UTC day and a Vietnam day (UTC+7) split differently |

```sql
-- Success rate per request, without test accounts and retries
WITH requests AS (
  SELECT request_id,
         BOOL_OR(status = 'success') AS succeeded
  FROM payment_attempts
  WHERE NOT is_test
  GROUP BY request_id
)
SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE succeeded) / NULLIF(COUNT(*), 0), 2) AS success_rate_pct
FROM requests;
```

## 4. Choosing the right denominator

The denominator decides what question the metric answers.

- **Churn**: customers active at the **start** of the period, not all customers ever.
- **Retention**: users in the **cohort**, including those who never came back (they are the point).
- **Revenue per customer**: all customers in the group, including those with zero purchases.
- **Rates by segment**: the segment's own denominator, not the company total.

A missing zero-row (a user with no activity) silently removes people from the denominator and makes every rate look better. In SQL this usually means starting from the population table and `LEFT JOIN`ing the activity.

## 5. Period and date attribution

- **Calendar vs rolling windows**: "March" vs "last 30 days". Rolling windows smooth weekly patterns but overlap.
- **Which date**: an order placed on 31 Mar and paid on 1 Apr belongs to March by order date, April by payment date.
- **Complete periods only**: comparing a full month with a month in progress always shows a fake drop.
- **Late-arriving data**: refunds and chargebacks arrive weeks later, so recent periods get revised.

## 6. The metric dictionary

A shared document (or table) with one entry per KPI is the single source of truth:

| Field | Example |
|---|---|
| Name | Payment success rate (per request) |
| Business meaning | Share of payment requests the customer completes, after retries |
| Formula | Requests with ≥ 1 successful attempt / all requests |
| Grain, window, time zone | Request; daily; UTC+7 |
| Filters | Excludes test accounts and merchant sandbox |
| Source | `payment_attempts` (one row per attempt) |
| Owner | Head of Payments |
| Target / thresholds | ≥ 98.5% green, < 97.5% red |
| Caveats | Before 2026-03 Android retries were logged as new requests |
| Version / changed on | v2, 2026-04-01 (retries collapsed) |

When a definition changes, give it a new version, recompute history if possible, and annotate dashboards so a step change is not mistaken for a real change.

## 7. Common mistakes

- Two teams using the same metric name with different formulas.
- Dropping users with zero activity from the denominator.
- Comparing an incomplete current period with a complete previous one.
- Changing a definition silently and reporting the jump as performance.
- Logging-convenience definitions ("active = opened the app") that do not reflect value.

## Key takeaways

- Specify numerator, denominator, grain, window, event definition, filters, attribution date and unit.
- Label alternative definitions explicitly (per session vs per user, exact vs rolling) instead of picking one silently.
- Exclusion rules (tests, duplicates, retries, refunds, time zone) are part of the metric.
- The denominator defines the question; keep the zero rows.
- Keep a versioned metric dictionary as the single source of truth.
