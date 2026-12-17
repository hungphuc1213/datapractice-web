# Funnel & Conversion Analysis

A funnel describes a user journey through a series of steps: visit → view a product → add to cart → checkout → purchase. Funnel analysis answers "where do we lose the most people?" and is daily work for analysts in e-commerce, fintech and apps.

Example table `events` (one row per event):

| user_id | event_time | event |
|---|---|---|
| 1 | 2026-02-01 09:00 | visit |
| 1 | 2026-02-01 09:03 | view_product |
| 1 | 2026-02-01 09:03 | view_product |
| 1 | 2026-02-01 09:10 | add_to_cart |
| 2 | 2026-02-01 10:00 | visit |
| 3 | 2026-01-31 06:00 | add_to_cart |
| 3 | 2026-02-01 11:00 | visit |

## 1. Count people, not events

A user can view products many times. A funnel counts **distinct users** reaching each step:

```sql
WITH steps(step_no, step) AS (
    VALUES (1, 'visit'), (2, 'view_product'), (3, 'add_to_cart'), (4, 'checkout'), (5, 'purchase')
)
SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users
FROM steps s
LEFT JOIN events e ON e.event = s.step
GROUP BY s.step_no, s.step
ORDER BY s.step_no;
```

The `steps` table (built with `VALUES`) fixes the order of the steps and guarantees a row, with 0, for a step nobody reached.

## 2. Conversion rates

- **Step conversion**: users at this step / users at the previous step → `LAG(users) OVER (ORDER BY step_no)`.
- **Overall conversion**: users at this step / users at the first step → `FIRST_VALUE(users) OVER (ORDER BY step_no)`.
- **Drop-off**: 100% − step conversion.

Always divide with `100.0` and `NULLIF(denominator, 0)`.

## 3. Ordered funnels

A simple funnel only asks "did they do this step?". An **ordered** funnel requires each step to happen after the previous one. User 3 above added to cart before visiting (reopening a saved cart): an ordered funnel does not count it.

```sql
WITH f AS (
    SELECT user_id,
           MIN(event_time) FILTER (WHERE event = 'visit')        AS t_visit,
           MIN(event_time) FILTER (WHERE event = 'view_product') AS t_view,
           MIN(event_time) FILTER (WHERE event = 'add_to_cart')  AS t_cart
    FROM events
    GROUP BY user_id
)
SELECT COUNT(t_visit)                                                AS visited,
       COUNT(*) FILTER (WHERE t_view >= t_visit)                     AS viewed,
       COUNT(*) FILTER (WHERE t_view >= t_visit AND t_cart >= t_view) AS carted
FROM f;
```

Pivot each user into one row with the first time of each step, then compare the timestamps. A comparison with NULL is not true, so users who never reached a step drop out on their own.

## 4. Time to convert

```sql
EXTRACT(EPOCH FROM first_purchase - first_visit) / 3600 AS hours_to_buy
```

Time to convert is usually right-skewed (a few people take days), so report the **median** (`PERCENTILE_CONT(0.5)`) rather than the mean.

## 5. Conversion within a time window

"Bought within the first 7 days" needs a clear boundary:

```sql
JOIN events e ON e.user_id = u.user_id
             AND e.event = 'purchase'
             AND e.event_time < u.signup_date + 7   -- end of day 7
```

`signup_date + 7` is midnight of day 8, so `<` keeps the full 7 days. Fix the window before comparing cohorts, otherwise recent cohorts (not 7 days old yet) look worse than they are.

## 6. A calendar with generate_series

A daily chart needs the days without orders too:

```sql
WITH cal AS (
    SELECT generate_series(DATE '2026-03-01', DATE '2026-03-14', INTERVAL '1 day')::date AS day
)
SELECT c.day, COUNT(e.user_id) AS purchases
FROM cal c
LEFT JOIN events e ON e.event = 'purchase'
                  AND e.event_time >= c.day AND e.event_time < c.day + 1
GROUP BY c.day
ORDER BY c.day;
```

Every condition on `events` must sit in `ON`; putting one in WHERE would delete the empty days.

## 7. The right denominator

Conversion by channel = buyers / **all users of the channel**. LEFT JOIN from `users` (the denominator) to the set of buyers (`SELECT DISTINCT user_id … WHERE event = 'purchase'`), so a channel without buyers shows 0% and a user who bought several times is counted once.

## Checklist

- Count `DISTINCT user_id`, not events.
- A `VALUES` step table fixes the order and keeps steps with 0 users.
- Ordered funnel: `MIN(...) FILTER` per step, then compare timestamps.
- Time to convert: EPOCH and the median.
- A clear time window; a calendar with `generate_series`.
