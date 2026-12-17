# Databases & SQL: First Steps

Before writing your first SQL query you need to know where the data lives and how it is organised. This lesson explains relational databases, how to read a schema and how the exercises on this site are graded.

## 1. What a relational database is

A **database** stores organised data so that many people and applications can read and write it safely. A **relational database** stores data as **tables** linked to each other. PostgreSQL, MySQL, SQL Server, BigQuery and Snowflake all use this model.

**SQL** (Structured Query Language) is how you ask a database questions. You describe **what** you want; the database decides **how** to get it.

## 2. Tables, rows and columns

A shop's `customers` table:

| customer_id | full_name | city | signup_date |
|---|---|---|---|
| 1 | Nguyen An | Ha Noi | 2025-03-02 |
| 2 | Tran Binh | Da Nang | 2025-04-18 |
| 3 | Le Chi | Ha Noi | 2025-05-07 |

- Each **row** (record) is one thing: one customer.
- Each **column** (field) is one attribute with a fixed **data type**: every value of `signup_date` is a date.
- The **grain** of a table answers "what is one row?". The grain of `customers` is one customer; the grain of `order_items` is one line of an order. Misreading the grain causes a large share of wrong numbers.

## 3. Primary and foreign keys

- **Primary key**: the column (or columns) that identifies each row uniquely, never duplicated and never NULL. Example: `customers.customer_id`.
- **Foreign key**: a column that points to the primary key of another table. Example: `orders.customer_id` says which customer placed the order.

```
customers (customer_id PK) 1 ──── n orders (order_id PK, customer_id FK)
orders    (order_id PK)    1 ──── n order_items (order_id FK, product_id FK)
products  (product_id PK)  1 ──── n order_items
```

**One-to-many** (1-n) is the most common relationship: one customer has many orders, one order has many lines. Joining from the "1" side to the "n" side multiplies rows. That is expected, but you must remember it when you count or add up.

## 4. Common PostgreSQL data types

| Type | Used for | Example |
|---|---|---|
| `INTEGER`, `BIGINT` | whole numbers | quantities, ids |
| `NUMERIC(p, s)` | exact decimals | money, rates |
| `TEXT`, `VARCHAR(n)` | strings | names, emails |
| `DATE` | a day | `2026-03-15` |
| `TIMESTAMP` | day + time | `2026-03-15 08:30:00` |
| `BOOLEAN` | true / false | `true`, `false` |

Two things to remember:

- `5 / 2` between two integers gives **2** (the decimals are cut off). Write `5 / 2.0` or `5::numeric / 2` to get 2.5.
- **NULL** means "unknown" or "missing". NULL is not 0 and not an empty string. `NULL = NULL` is not true, so you test with `IS NULL`.

## 5. Read the schema before writing a query

Every exercise has a **Data** section listing the tables, columns, types and descriptions. Before typing, answer:

1. What is one row of each table (grain)?
2. Which columns link the tables?
3. Which columns can be NULL, which hold uncleaned text?
4. Which output columns are required, in which order, with which rounding?

Five minutes reading the schema saves many wrong submissions.

## 6. Your first query

```sql
SELECT full_name, city
FROM customers
WHERE city = 'Ha Noi'
ORDER BY full_name;
```

Read it top to bottom: take `full_name` and `city`, from `customers`, keep the customers in Ha Noi, sort by name. Text goes in **single quotes** `'...'`; double quotes `"..."` are for column or table names.

## 7. How practice works on this site

- **Run** executes your query on the sample data (Test case 1) so you see the result immediately.
- **Submit** grades the query on the public tests and on a **hidden dataset** that differs from the sample. Typing the numbers you see will not pass.
- Only `SELECT` / `WITH` statements are allowed; the database is PostgreSQL.
- Results are compared on **column names**, **values** and **row order** when the statement asks for sorting.

## Checklist

- Know the grain of every table before you JOIN or GROUP BY.
- Tell primary keys from foreign keys to pick the right join condition.
- Watch out for NULL and for integer division.
- Name the output columns exactly as the statement asks.
