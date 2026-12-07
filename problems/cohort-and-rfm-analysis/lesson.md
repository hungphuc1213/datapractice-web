# Cohort & RFM Analysis

Two of the most requested analyses in e-commerce, fintech and subscriptions:

- **Cohort retention**: of the users who started in month X, what share is still active 1, 2, 3 … months later?
- **RFM**: score each customer by **R**ecency (how recently they bought), **F**requency (how often) and **M**onetary (how much), then group them into segments such as *Champions* or *At risk*.

Both are built from techniques you already know (GROUP BY, CTEs, window functions, dates). Example table `payments(user_id, paid_at, amount)`.

## Part A: Cohorts

![A cohort retention triangle](/lessons/cohort-and-rfm-analysis/cohort-triangle.svg)

### Step 1: assign each user to a cohort

The cohort is usually the month of the **first** qualifying event (first paid order, install, signup):

```sql
WITH first_paid AS (
  SELECT user_id, DATE_TRUNC('month', MIN(paid_at))::date AS cohort_month
  FROM payments
  WHERE amount > 0                 -- "paid" only, as the statement defines
  GROUP BY user_id
)
SELECT cohort_month, COUNT(*) AS new_users
FROM first_paid
GROUP BY cohort_month
ORDER BY cohort_month;
```

### Step 2: month number of each activity

Month 0 = the cohort month itself. Compute the difference in **calendar months**, not days / 30:

```sql
WITH first_paid AS (...),
activity AS (
  SELECT DISTINCT p.user_id, f.cohort_month,
         DATE_TRUNC('month', p.paid_at)::date AS active_month
  FROM payments p JOIN first_paid f USING (user_id)
)
SELECT user_id, cohort_month, active_month,
       (EXTRACT(YEAR FROM active_month) - EXTRACT(YEAR FROM cohort_month)) * 12
     + (EXTRACT(MONTH FROM active_month) - EXTRACT(MONTH FROM cohort_month)) AS month_number
FROM activity;
```

Jan 31 → Feb 1 is month 1 even though only one day passed; that is what "calendar month" means. `DISTINCT` matters: a user paying 3 times in March counts **once** for March.

### Step 3: retention matrix

```sql
WITH ..., numbered AS (...)
SELECT cohort_month,
       COUNT(DISTINCT user_id) FILTER (WHERE month_number = 0) AS m0,
       COUNT(DISTINCT user_id) FILTER (WHERE month_number = 1) AS m1,
       COUNT(DISTINCT user_id) FILTER (WHERE month_number = 2) AS m2,
       ROUND(100.0 * COUNT(DISTINCT user_id) FILTER (WHERE month_number = 1)
             / COUNT(DISTINCT user_id) FILTER (WHERE month_number = 0), 1) AS m1_pct
FROM numbered
GROUP BY cohort_month
ORDER BY cohort_month;
```

| cohort_month | m0 | m1 | m2 | m1_pct |
|---|---|---|---|---|
| 2026-01-01 | 200 | 80 | 60 | 40.0 |
| 2026-02-01 | 150 | 66 | NULL… | 44.0 |

The denominator is always the **cohort size** (m0), not the previous month.

### Day-N retention (apps)

"Day-1 / Day-7 retention" uses days since install: `active_date - install_date = 1` (or 7). Again divide by the number of installs in the cohort, and decide whether "Day 7" means **exactly** day 7 or **within** 7 days: follow the statement.

## Part B: RFM

![RFM scores and segments](/lessons/cohort-and-rfm-analysis/rfm-segments.svg)

### Step 1: raw values per customer

Pick a fixed **reference date** (given in the statement, or the day after the last order), never `NOW()`, otherwise the answer changes every day.

```sql
WITH rfm_raw AS (
  SELECT user_id,
         DATE '2026-07-01' - MAX(paid_at)::date AS recency_days,   -- smaller = better
         COUNT(*)                                 AS frequency,
         SUM(amount)                              AS monetary
  FROM payments
  WHERE amount > 0
  GROUP BY user_id
)
SELECT * FROM rfm_raw;
```

### Step 2: scores 1–5 with NTILE

```sql
SELECT user_id, recency_days, frequency, monetary,
       NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,   -- most recent → 5
       NTILE(5) OVER (ORDER BY frequency ASC)     AS f_score,   -- most frequent → 5
       NTILE(5) OVER (ORDER BY monetary ASC)      AS m_score
FROM rfm_raw;
```

- Watch the direction: low recency is good, so order recency **DESC** for the score to rise with recency.
- `NTILE` splits ties arbitrarily across buckets. If the statement uses fixed thresholds (`CASE WHEN recency_days <= 30 THEN 5 …`), use CASE instead.
- Add a tie-break (`ORDER BY frequency, user_id`) to make NTILE deterministic.

### Step 3: RFM code and segments

```sql
SELECT user_id,
       r_score::text || f_score::text || m_score::text AS rfm_code,   -- e.g. '545'
       CASE
         WHEN r_score >= 4 AND f_score >= 4 THEN 'Champions'
         WHEN r_score >= 3 AND f_score >= 3 THEN 'Loyal'
         WHEN r_score <= 2 AND f_score >= 3 THEN 'At risk'
         WHEN r_score <= 2                  THEN 'Hibernating'
         ELSE 'Potential'
       END AS segment
FROM scored;
```

The segment rules come from the business (and the statement). Order the CASE from the most specific rule to the most general.

## How the results are used

- Cohorts: did the onboarding change in March improve month-1 retention for the March cohort vs earlier ones?
- RFM: send win-back offers to *At risk*, early access to *Champions*, and measure each segment's revenue share.

## Checklist

- Cohort = month of the first **qualifying** event; activity counted once per user per month (DISTINCT).
- Month number in calendar months; denominator = cohort size.
- RFM reference date fixed, not NOW(); recency direction correct.
- NTILE vs fixed thresholds as the statement says; deterministic tie-break.
- Segment CASE ordered from specific to general.
