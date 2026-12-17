# Case Study: E-commerce Business Review

The last topic of Intermediate SQL puts everything together (CTEs, window functions, FILTER, ROLLUP, cohorts) into the **monthly business review** of NovaMart, a fictional online marketplace. This is the kind of report analysts present to leadership every month.

## 1. Data

```
customers (customer_id PK, city, signup_date)
orders    (order_id PK, customer_id FK, order_date, status, amount)
```

`status` is `'delivered'`, `'cancelled'` or `'returned'`. Revenue counts delivered orders only.

## 2. What a business review answers

| Question | Metric | SQL technique |
|---|---|---|
| Is revenue going up or down? | revenue, MoM %, YTD | `DATE_TRUNC`, `LAG`, `SUM() OVER (PARTITION BY year ORDER BY month)` |
| Where does growth come from? | new vs returning customers | `MIN() OVER (PARTITION BY customer)`, `FILTER` |
| Which market leads? | top cities per quarter | `DENSE_RANK() OVER (PARTITION BY quarter …)` |
| Do customers come back? | 30-day repeat rate | `MIN() OVER`, `BOOL_OR` |
| What are we losing? | cancel and return rates, lost revenue | `FILTER`, `ROLLUP` |
| One-page summary | monthly KPI table | several aggregate CTEs, then JOIN |

## 3. MoM and YTD

```sql
WITH m AS (
    SELECT DATE_TRUNC('month', order_date)::date AS month_start, SUM(amount) AS revenue
    FROM orders WHERE status = 'delivered' GROUP BY 1
)
SELECT month_start, revenue,
       ROUND((revenue - LAG(revenue) OVER (ORDER BY month_start)) * 100.0
             / LAG(revenue) OVER (ORDER BY month_start), 1) AS mom_pct,
       SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month_start)
                          ORDER BY month_start) AS ytd_revenue
FROM m;
```

- MoM divides by the **previous** month, not the current one.
- YTD restarts every January thanks to `PARTITION BY` year.
- A month without orders has no row: build a month series with `generate_series` first if you need one.

## 4. New vs returning customers

A customer is **new** in the month of their first delivered order and **returning** in later months:

```sql
MIN(DATE_TRUNC('month', order_date)::date) OVER (PARTITION BY customer_id) AS first_month
```

The definition must be explicit: is the first month based on **delivered** orders or on any order? on the sign-up month or the first purchase? Each choice gives a different number, so write the definition under the chart.

## 5. KPI table: aggregate separately, then combine

The metrics come from tables with different grains (orders, sign-ups). Do not join the raw tables and then count (fan-out). Bring each source to the **same monthly grain** in its own CTE, then join the summaries:

```sql
WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month_start, … FROM orders GROUP BY 1),
     s AS (SELECT DATE_TRUNC('month', signup_date)::date AS month_start, COUNT(*) AS new_signups
           FROM customers GROUP BY 1)
SELECT m.*, COALESCE(s.new_signups, 0) AS new_signups
FROM m LEFT JOIN s ON s.month_start = m.month_start;
```

## 6. From numbers to a story

The query is half the job. For each result table, write:

1. **What happened?** "March revenue grew 18% over February."
2. **Why?** "70% of the growth came from returning customers in Ha Noi."
3. **What should we do?** "Extend the membership program to Da Nang, where the repeat rate is lowest."

Each exercise of this topic has an "Insight" question to practise this step.

## Checklist

- Write the definition of every metric (which statuses, which date).
- MoM divides by the previous period; YTD resets every year.
- Rank within each period with `PARTITION BY`.
- Bring each source to the same grain before joining.
- Every table of numbers comes with a conclusion and a recommendation.
