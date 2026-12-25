# Writing SQL with AI

An AI assistant writes a forty-line query in five seconds. It runs without errors and the chart looks fine. Two weeks later, Finance reports that revenue was overstated by 18%, and the cause turns out to be one wrong join.

AI makes writing much faster, so your part of the work becomes reading carefully. This lesson shows you where to look first in an unfamiliar query, the three mistakes AI makes most often, and four checks that take about five minutes.

## Prepare a context card

The model knows SQL but not your tables. Instead of explaining them each time, write a short description once and paste it at the start of every conversation.

```prompt-good
Database: PostgreSQL 16
Tables:
orders(order_id PK, customer_id, order_ts timestamp, status, amount): one row = one order
payments(payment_id PK, order_id FK, paid_amount, paid_at): an order can have 0, 1 or several payments
Rules: revenue = SUM(orders.amount) where status = 'completed'
Amounts are in VND. order_ts is local time (Asia/Ho_Chi_Minh).
Note: test accounts have customer_id < 100, exclude them.
```

The sentence "one order can have 0, 1 or many payments" looks ordinary, but it prevents two mistakes at once: counting an order twice, and losing the orders that were not paid yet.

To write the card quickly, copy the column names and types from the table definition, then add what the database does not record: the grain, the business rules and the easy mistakes.

## Read the query in order of risk

Many people read from `SELECT` downwards. That part actually has the fewest errors. Start with `FROM` and `JOIN`, where rows can multiply or disappear.

![Read a query in order of risk](/lessons/ai-assisted-sql/read-order.svg)

| Order | Part | Question |
|---|---|---|
| 1 | `FROM` and `JOIN` | What does one row represent after each join? |
| 2 | `WHERE` | Which rows disappear? Are dates and NULL handled? |
| 3 | `GROUP BY` | Is this the level of the question? |
| 4 | Calculations | Integer division? Average of averages? |
| 5 | `SELECT` | Names, rounding, order |

## Mistake one: rows multiply

When the second table has several rows matching one row of the first, the join repeats that row. This is called **fan-out**, and every sum after it is inflated.

![Fan-out in a join](/lessons/ai-assisted-sql/fan-out.svg)

Take order 7. It is worth 500 and was paid in two parts, 300 and 200. After joining `orders` to `payments`, order 7 sits on two rows and each row carries the value 500, so `SUM(amount)` returns 1,000.

```sql
-- Wrong: the amount is repeated for each payment
SELECT SUM(o.amount) AS revenue, SUM(p.paid_amount) AS paid
FROM orders o JOIN payments p ON p.order_id = o.order_id;

-- Right: one row per order before the join
WITH pay AS (
    SELECT order_id, SUM(paid_amount) AS paid
    FROM payments GROUP BY order_id
)
SELECT SUM(o.amount) AS revenue, SUM(COALESCE(pay.paid, 0)) AS paid
FROM orders o LEFT JOIN pay ON pay.order_id = o.order_id;
```

Many people try `SUM(DISTINCT amount)`. It seems to repair order 7, but it also merges two different orders that happen to cost 500. Bring the payments table to one row per order before joining instead.

## Mistake two: rows disappear

This one is harder to notice because there is no warning. AI-written queries usually lose rows in three ways:

| Pattern | What disappears | Repair |
|---|---|---|
| `JOIN` where `LEFT JOIN` is needed | Stores without a sale | Start from the full list, `LEFT JOIN` |
| A `LEFT JOIN` filtered in `WHERE` | The same rows, again | Move the condition into `ON` |
| `status <> 'cancelled'` | Rows where status is NULL | `status IS DISTINCT FROM 'cancelled'` |

The query below keeps every store, even one that sold nothing in June:

```sql
-- Every store stays, even with no order in June
SELECT s.store_name, COUNT(o.order_id) AS orders
FROM stores s
LEFT JOIN orders o
       ON o.store_id = s.store_id
      AND o.order_ts >= DATE '2026-06-01'
      AND o.order_ts <  DATE '2026-07-01'
GROUP BY s.store_name;
```

Notice `COUNT(o.order_id)`. With `COUNT(*)`, a store without orders would still be counted as 1.

## Mistake three: the last day of the month is missing

`BETWEEN '2026-06-01' AND '2026-06-30'` looks perfectly reasonable. On a timestamp column, however, it stops at midnight at the start of 30 June, so almost the whole last day is left out, about 3% of the month's sales.

```sql
WHERE order_ts >= DATE '2026-06-01'
  AND order_ts <  DATE '2026-07-01'   -- the first day we do NOT want
```

This version works for dates and timestamps, and you never have to remember how many days the month has.

## Four checks in five minutes

| Check | How | What it finds |
|---|---|---|
| Total | Compare the sum with the source table alone | Fan-out, lost rows |
| Grain | `COUNT(*)` against `COUNT(DISTINCT key)` | Duplicates |
| One case | Follow one order by hand | Wrong logic |
| Edges | First day, last day, NULL, zero | Boundaries |

The total check usually tells you the most. Suppose the report says 11.8 billion, while summing completed orders directly from `orders` gives 10.0 billion. The report is 18% higher, so rows were probably multiplied. If it were lower, you would look for lost rows. You know which kind of error to look for before reading a single line of the query.

You can ask AI to write the check queries, as long as you run them and read the results yourself:

```prompt
Here is the query you wrote and the table definitions. Write 3 short control queries:
1) the total from the source table alone, 2) a list of keys that appear more than once, 3) rows of the first and the last day.
Say which result would prove that the main query is wrong.
```

> [!TRY]
>
> ```sql
> SELECT c.city, SUM(o.amount) AS revenue, COUNT(o.order_id) AS orders
> FROM customers c
> LEFT JOIN orders o ON o.customer_id = c.customer_id
> LEFT JOIN reviews r ON r.order_id = o.order_id
> WHERE o.status = 'completed'
> GROUP BY c.city;
> ```
>
> One order can have many reviews, and the team wants to see all cities. This query has two mistakes. Can you find them?

> [!ANSWER]
>
> The first is fan-out: `reviews` repeats each order once per review. The table is not even used, so simply remove it.
>
> The second is lost rows: `WHERE o.status = ...` drops the cities without a completed order. Move the condition into the `ON` of the first join, then use `COALESCE(SUM(o.amount), 0)` so those cities show 0.

## In short

A query that runs is not necessarily right. Read the joins first and the column names last. When a total is unusually high, look for multiplied rows; when it is low, look for lost ones. For a period, use `>=` the first day and `<` the first day of the next period.
