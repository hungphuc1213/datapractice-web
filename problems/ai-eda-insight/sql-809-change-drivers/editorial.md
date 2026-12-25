## Approach

1. Check: the sum of `change` must equal the total change.
2. Pivot with FILTER so that a category is kept when it has only one quarter.
3. Divide each change by the same denominator so the contributions add up to total growth.

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Compute how much each category contributes to the revenue change between the two quarters.
Some categories were sold in only one of the two quarters. Keep them all and count the missing quarter as 0.
```

## Reference query

```sql
WITH q AS (
    SELECT MIN(quarter) AS q0, MAX(quarter) AS q1 FROM category_revenue
),
c AS (
    SELECT r.category,
           COALESCE(SUM(r.revenue) FILTER (WHERE r.quarter = q.q0), 0) AS revenue_before,
           COALESCE(SUM(r.revenue) FILTER (WHERE r.quarter = q.q1), 0) AS revenue_after
    FROM category_revenue r
    CROSS JOIN q
    GROUP BY r.category
)
SELECT category, revenue_before, revenue_after, revenue_after - revenue_before AS change,
       ROUND((revenue_after - revenue_before) * 100.0 / SUM(revenue_before) OVER (), 2) AS contribution_pp
FROM c
ORDER BY change, category;
```

## Common mistakes

- INNER JOIN between the quarters loses new and discontinued categories
- divides by the category's own revenue

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
