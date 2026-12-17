# Set Operations & Advanced GROUP BY

This lesson has two parts. First, set operations: comparing two lists (customers of both channels, last year's customers who have not come back). Then reports with several levels of totals: subtotals, grand totals and pivot tables, all in one query.

Example table `sales`:

| sale_id | customer_id | region | channel | category | amount | returned |
|---|---|---|---|---|---|---|
| 1 | 7 | North | online | Phones | 9000000 | false |
| 2 | 7 | North | store | Audio | 1500000 | false |
| 3 | 9 | South | online | Phones | 8000000 | true |
| 4 | 4 | South | store | Laptops | 21000000 | false |

## 1. UNION, INTERSECT, EXCEPT

They combine the **results** of two SELECTs with the same number of columns and compatible types:

| Operation | Keeps | Removes duplicates? |
|---|---|---|
| `A UNION B` | rows in A or B | yes |
| `A UNION ALL B` | every row of A, then of B | no |
| `A INTERSECT B` | rows in both A and B | yes |
| `A EXCEPT B` | rows in A that are not in B | yes |

```sql
-- Customers who bought in both channels
SELECT customer_id FROM sales WHERE channel = 'online'
INTERSECT
SELECT customer_id FROM sales WHERE channel = 'store';   -- 7
```

- `EXCEPT` has a direction: `A EXCEPT B` differs from `B EXCEPT A`.
- Rows are compared **as a whole**: if each side adds a label column, the labels must match for two rows to be equal.
- The `ALL` variants (`INTERSECT ALL`, `EXCEPT ALL`) keep duplicates and subtract occurrence by occurrence; rarely what you want.
- There is one `ORDER BY`, at the very end. Use parentheses to make the order explicit when you chain operations.

## 2. Conditional aggregation with FILTER

```sql
SELECT region,
       SUM(amount) FILTER (WHERE NOT returned)                        AS net_revenue,
       SUM(amount) FILTER (WHERE NOT returned AND channel = 'online') AS online_revenue,
       COUNT(*)    FILTER (WHERE returned)                            AS returned_sales
FROM sales
GROUP BY region;
```

`FILTER (WHERE …)` aggregates only the rows that meet the condition, like `SUM(CASE WHEN … THEN amount END)` but easier to read. A FILTER that matches nothing makes `SUM` return NULL: wrap it in `COALESCE(…, 0)`.

For a return rate, do **not** filter `returned` in WHERE: you would remove the very rows you need to count.

## 3. Pivot: one column per value

```sql
SELECT category,
       COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 1), 0) AS jan,
       COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 2), 0) AS feb,
       COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 3), 0) AS mar
FROM sales
WHERE sale_date >= '2026-01-01' AND sale_date < '2026-04-01'
GROUP BY category;
```

SQL does not create columns from the data: you write each column yourself.

## 4. GROUPING SETS, ROLLUP, CUBE

| Syntax | Same as the GROUP BYs |
|---|---|
| `GROUPING SETS ((region), (channel), ())` | by region; by channel; total |
| `ROLLUP (region, category)` | (region, category); (region); () |
| `CUBE (region, category)` | (region, category); (region); (category); () |

```sql
SELECT region, category, SUM(amount) AS revenue
FROM sales
WHERE NOT returned
GROUP BY ROLLUP (region, category);
```

The result holds the detail rows, one subtotal per region (`category` is NULL) and one grand total (both NULL). Column order matters: `ROLLUP (region, category)` gives subtotals per region, `ROLLUP (category, region)` per category.

## 5. GROUPING(): a total's NULL vs a real NULL

`GROUPING(col)` is 1 on a total row that rolled the column up, 0 on real data:

```sql
SELECT CASE WHEN GROUPING(region) = 1 THEN 'All regions' ELSE region END AS region,
       CASE WHEN GROUPING(category) = 1 THEN 'All categories' ELSE category END AS category,
       SUM(amount) AS revenue
FROM sales
GROUP BY ROLLUP (region, category)
ORDER BY GROUPING(region), sales.region, GROUPING(category), sales.category;
```

Use `GROUPING()` in `ORDER BY` to put each subtotal right after its group and the grand total last. ROLLUP totals are recomputed on **all the underlying rows**, so a rate on a total row is the true rate, not an average of the sub-rates.

## Checklist

- Pick the right set operation and the right direction for EXCEPT; drop `ALL` unless you need duplicates.
- Conditional aggregation with FILTER, then COALESCE to 0.
- Pivot = one FILTER per column.
- ROLLUP for hierarchical subtotals, CUBE for every combination, GROUPING SETS for a hand-picked list.
- Label and sort total rows with `GROUPING()`.
