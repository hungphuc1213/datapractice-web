# Query Performance & Clean SQL

On a table of a few thousand rows every query is fast. On tables of hundreds of millions of rows at a real company, a careless query can run for tens of minutes, cost money (BigQuery and Snowflake bill by the data scanned) and slow down everyone else. This lesson explains how PostgreSQL runs a query and how to write SQL that is both fast and easy to read.

## 1. What the database does with your query

1. **Parse**: check the syntax.
2. **Plan**: the optimizer considers many ways to execute it (scan the table or use an index, which join method, which join order) and picks the one with the lowest **estimated cost**, based on table statistics.
3. **Execute**: run the chosen plan.

You write **what**, the optimizer decides **how**. The way you write it can still help or hinder the optimizer.

## 2. EXPLAIN and EXPLAIN ANALYZE

```sql
EXPLAIN
SELECT * FROM orders WHERE customer_id = 42;
```

```
Index Scan using ix_orders_customer on orders  (cost=0.43..12.50 rows=9 width=64)
  Index Cond: (customer_id = 42)
```

- `EXPLAIN` prints the plan and its **estimated** cost without running the query.
- `EXPLAIN ANALYZE` runs it and adds the **actual** time and row counts.
- Read from the inside out (the most indented node runs first). Common nodes: `Seq Scan` (whole table), `Index Scan` / `Index Only Scan`, `Hash Join`, `Nested Loop`, `Merge Join`, `Sort`, `HashAggregate`.
- When the estimated `rows` is far from the actual `rows`, the optimizer misunderstands the data and is likely to pick a bad plan.

## 3. Indexes

An **index** is like the index at the back of a book: instead of reading every page, the database looks up the index and jumps to the right place. A B-tree index (the default) helps `=`, `<`, `>`, `BETWEEN`, `LIKE 'abc%'` (in PostgreSQL only with the `C` collation or `text_pattern_ops`) and `ORDER BY` on the indexed column.

The price: indexes take space and slow down INSERT / UPDATE. An index pays off when the filter keeps a **small fraction** of the table; to fetch 60% of a table, a full scan is faster.

As an analyst you rarely create indexes yourself, but you should know which columns have one (usually primary keys, foreign keys, date columns) and write conditions that can use them.

## 4. Filters that can use an index (sargable)

Wrapping a column in a function makes its index useless:

| Cannot use the index | Rewrite |
|---|---|
| `WHERE DATE(ordered_at) = '2026-03-14'` | `WHERE ordered_at >= '2026-03-14' AND ordered_at < '2026-03-15'` |
| `WHERE EXTRACT(YEAR FROM order_date) = 2025` | `WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01'` |
| `WHERE amount * 1.1 > 1000000` | `WHERE amount > 1000000 / 1.1` |
| `WHERE LOWER(email) = 'a@x.com'` | store emails in lowercase, or index `LOWER(email)` |
| `WHERE name LIKE '%an'` | no simple fix: a leading `%` always scans |

Rule: keep the **bare column** on one side and move the calculation to the constant side.

## 5. Read less data

- **No `SELECT *`** in queries that will live on: select the columns you need. In columnar warehouses (BigQuery, Snowflake) the number of columns drives the cost.
- **Filter early**: WHERE conditions before JOIN and GROUP BY reduce the rows to process.
- **Aggregate before joining** large tables: joining 1,000 summary rows is faster than joining 10 million raw rows, and avoids fan-out.
- **Use `LIMIT` while exploring**, but remember `LIMIT` does not make the query cheaper if an `ORDER BY` over the whole table comes before it.
- **`EXISTS` instead of `IN (big subquery)`** when you only need "is there one"; with `NOT IN`, a single NULL in the subquery returns nothing, so `NOT EXISTS` is safer.
- **`UNION ALL` instead of `UNION`** when you know there are no duplicates: UNION must sort or hash to remove them.
- **`COUNT(DISTINCT …)` is expensive** on large tables; use it only when you truly need distinct counts.

## 6. Writing readable SQL

Queries are read far more often than they are written. A simple convention:

```sql
WITH completed AS (            -- 1. one CTE per step, named after its content
    SELECT order_id, customer_id, order_date
    FROM orders
    WHERE status = 'completed'
),
revenue_per_customer AS (
    SELECT c.customer_id,
           SUM(oi.quantity * p.unit_price) AS revenue
    FROM completed c
    JOIN order_items oi ON oi.order_id = c.order_id     -- 2. short, consistent aliases
    JOIN products p     ON p.product_id = oi.product_id
    GROUP BY c.customer_id                              -- 3. GROUP BY column names
)
SELECT customer_id, revenue
FROM revenue_per_customer
ORDER BY revenue DESC;
```

- Keywords in UPPER CASE, table and column names in lowercase `snake_case`.
- One column per line when the list is long; align the `AS`.
- CTEs instead of deeply nested subqueries: read top to bottom like steps.
- `--` comments for business rules that are not obvious ("completed orders only").
- Always prefix columns with the table alias when there is a JOIN.

## 7. Review your own query before sending it

1. Is the result grain right? Any duplicates (`COUNT(*)` vs `COUNT(DISTINCT key)`)?
2. Does a JOIN drop rows (INNER instead of LEFT) or multiply them (fan-out)?
3. Are NULLs handled (COALESCE, NULLIF, `IS NULL`)?
4. Do time filters use a half-open range?
5. Do the totals match a trusted reference number?
6. Does the query read unnecessary data (SELECT *, no time filter)?

## Checklist

- Use `EXPLAIN` / `EXPLAIN ANALYZE` when a query is slow.
- Keep the column bare in filters so its index can be used.
- Select needed columns, filter early, aggregate before joining.
- `UNION ALL`, `NOT EXISTS` when they fit.
- Named CTEs, consistent formatting, comments for business rules.
