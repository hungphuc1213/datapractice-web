# SQL Basics: SELECT & Filtering

SQL (Structured Query Language) is how analysts ask a database for data. A query describes **what** you want, not how to fetch it; the database decides the how. This lesson covers everything the problems in this topic need: `SELECT`, aliases, `DISTINCT`, `WHERE` with its operators, `NULL`, `ORDER BY` and `LIMIT`.

All examples use this small table `products`:

| product_id | name | category | price | rating | stock | launched_at |
|---|---|---|---|---|---|---|
| 1 | Cat Tower | cat | 89.0 | 4.6 | 12 | 2021-03-15 |
| 2 | Dog Leash | dog | 15.5 | 4.1 | 0 | 2019-07-01 |
| 3 | Catnip Toy | cat | 4.0 | NULL | 150 | 2023-01-20 |
| 4 | Fish Food | fish | 7.5 | 3.9 | NULL | 2018-11-05 |
| 5 | Dog Bed | dog | 45.0 | 4.8 | 7 | 2022-12-31 |

## 1. SELECT and FROM: pick columns

```sql
SELECT name, price
FROM products;
```

`SELECT *` returns every column. It is fine to explore, but in a graded answer list exactly the columns the problem asks for, **in that order**.

You can compute new columns:

```sql
SELECT name, price, price * 1.1 AS price_with_vat
FROM products;
```

## 2. Aliases with AS

`AS` renames a column (or a table) in the result. The checker compares column names, so use the exact names from the statement.

```sql
SELECT p.name AS product_name, p.price AS unit_price
FROM products AS p;
```

- A column alias can be used in `ORDER BY`, but **not** in `WHERE` (WHERE runs before SELECT, see section 7).
- Use double quotes only when an alias has spaces: `AS "Unit Price"`.

## 3. DISTINCT: remove duplicate rows

`DISTINCT` works on the **whole row** you select, not on one column.

```sql
SELECT DISTINCT category FROM products;          -- cat, dog, fish
SELECT DISTINCT category, price FROM products;   -- unique (category, price) pairs
```

`COUNT(DISTINCT category)` counts unique values (3 here).

## 4. WHERE: filter rows

![WHERE keeps the rows where the condition is true](/lessons/intro-to-sql/where-filter.svg)

```sql
SELECT name, price
FROM products
WHERE category = 'dog' AND price < 20;   -- Dog Leash
```

| Operator | Example | Meaning |
|---|---|---|
| `=`, `<>`, `<`, `>=` … | `price >= 10` | comparison |
| `AND`, `OR`, `NOT` | `a AND (b OR c)` | combine conditions |
| `IN (...)` | `category IN ('cat','fish')` | equals one of the values |
| `BETWEEN x AND y` | `price BETWEEN 5 AND 50` | **inclusive** on both ends |
| `LIKE` | `name LIKE 'Cat%'` | `%` = any text, `_` = exactly one character |

**Precedence trap:** `AND` binds tighter than `OR`.

```sql
-- Wrong: means  category = 'cat'  OR  (category = 'dog' AND price < 20)
WHERE category = 'cat' OR category = 'dog' AND price < 20
-- Right
WHERE (category = 'cat' OR category = 'dog') AND price < 20
```

**LIKE trap:** `'Cat%'` matches *Cat Tower* and *Catnip Toy*. If the statement says "names that start with the word Cat", decide whether *Catnip* should match, and read the statement carefully.

## 5. NULL: the missing value

`NULL` means "unknown". Any comparison with NULL is unknown, so the row is dropped by WHERE.

```sql
WHERE rating = NULL      -- always returns nothing!
WHERE rating IS NULL     -- correct: Catnip Toy
WHERE rating IS NOT NULL
```

- `NOT IN (...)` with a NULL inside the list returns no rows. Prefer `NOT EXISTS` later on.
- `COALESCE(stock, 0)` replaces NULL with a default value.
- "Missing rating **or** stock": `WHERE rating IS NULL OR stock IS NULL` (Catnip Toy, Fish Food).

## 6. ORDER BY and LIMIT

```sql
SELECT name, rating
FROM products
WHERE rating IS NOT NULL
ORDER BY rating DESC, name ASC   -- tie-break by name
LIMIT 3;
```

- Default order is `ASC`. In PostgreSQL NULL sorts **last** in ASC and **first** in DESC; use `NULLS LAST` to control it.
- Without `ORDER BY` the row order is not guaranteed. `LIMIT` without `ORDER BY` returns random-looking rows.
- "Top 5" questions need a deterministic tie-break (a second sort column) when the statement asks for one.

## 7. The logical order of a query

You write `SELECT … FROM … WHERE … ORDER BY … LIMIT`, but the database evaluates:

![Written order vs logical order of a query](/lessons/intro-to-sql/logical-order.svg)

1. `FROM`: which table
2. `WHERE`: keep rows
3. `SELECT`: compute columns and aliases, then `DISTINCT`
4. `ORDER BY`: sort (aliases are visible here)
5. `LIMIT`: cut

This explains why an alias works in ORDER BY but not in WHERE.

## 8. Simple calculations and dates

```sql
SELECT name,
       ROUND(price * 0.9, 2) AS sale_price,
       EXTRACT(YEAR FROM launched_at) AS launch_year
FROM products
WHERE launched_at BETWEEN '2018-01-01' AND '2022-12-31';
```

`BETWEEN` on dates is inclusive. With timestamps, `'2022-12-31'` means midnight, so prefer `launched_at < '2023-01-01'` to include the whole last day.

## Checklist before you submit

- Exact columns, exact names, exact order?
- Every condition from the statement is in WHERE, with parentheses around OR?
- NULL handled with `IS NULL` / `IS NOT NULL`?
- `DISTINCT` only when the statement asks for unique rows?
- `ORDER BY` + tie-break when the result must be sorted or limited?
