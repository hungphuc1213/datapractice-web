# Reading a Data Table

Almost every analysis starts with a table. This lesson teaches you to read one correctly: what a row means, what each column holds, and how tables connect. It is an introduction; the SQL course and the BI data modelling lessons go deeper.

## 1. Rows, columns, data types

The `orders` table:

| order_id | customer_id | order_date | quantity | amount | status | is_first_order |
|---|---|---|---|---|---|---|
| 1001 | C07 | 2026-03-02 | 2 | 250000 | completed | true |
| 1002 | C12 | 2026-03-02 | 1 | 90000 | cancelled | true |
| 1003 | C07 | 2026-03-05 | 3 | 410000 | completed | false |

- A **row** (record) is one occurrence of something: here, one order.
- A **column** (field) is one attribute of that thing, with a single **data type**:

| Type | Example column | Note |
|---|---|---|
| Integer | `quantity` | Whole numbers |
| Decimal / numeric | `amount` | Money is usually stored as an exact decimal, not a float |
| Text / string | `status`, `customer_id` | IDs are often text even when they look like numbers |
| Date / timestamp | `order_date` | Stored as a real date, not as text like `02/03/2026` |
| Boolean | `is_first_order` | true / false |

A column with the wrong type causes silent errors: a date stored as text sorts `10/03` before `9/03`.

## 2. Primary key and foreign key

- A **primary key (PK)** uniquely identifies each row and is never empty. In `orders`, `order_id` is the PK: no two orders share it.
- A **foreign key (FK)** is a column that points to the primary key of another table. `orders.customer_id` points to `customers.customer_id`.

![Primary and foreign keys](/lessons/fnd-tables-and-keys/primary-foreign-keys.svg)

```tablejoin
customers | customer_id* | city
C07 | HCMC
C12 | Hanoi
---
orders | order_id* | customer_id> | amount
1001 | C07 | 250000
1002 | C12 | 90000
1003 | C07 | 410000
```

Keys are what let you **join** tables later in SQL: "revenue by city" needs both tables linked through `customer_id`.

## 3. Fact and dimension tables

In a warehouse, tables usually play one of two roles:

![A star schema with fact and dimension tables](/lessons/fnd-tables-and-keys/star-schema.svg)

| | **Fact table** | **Dimension table** |
|---|---|---|
| Holds | Events / transactions with numbers to add up | Descriptions used to filter and group |
| Examples | `orders`, `payments`, `app_sessions` | `customers`, `products`, `stores`, `dates` |
| Size | Many rows, grows every day | Fewer rows, changes slowly |
| Typical columns | Keys + measures (`amount`, `quantity`) | Key + attributes (`city`, `category`, `tier`) |

A simple rule: if you want to **sum or count** it, it is probably in a fact table; if you want to **group or filter by** it, it is probably in a dimension.

## 4. Grain

The **grain** of a table is what one row represents. Always state it before calculating:

- `orders`: one row per order.
- `order_items`: one row per product in an order.
- `daily_store_sales`: one row per store per day.

Mixing grains is a classic mistake. If you join `orders` (one row per order) to `order_items` (several rows per order) and then sum `orders.amount`, each order's amount is counted once per item and revenue is inflated.

## Key takeaways

- Row = one occurrence; column = one attribute with one data type.
- Primary key identifies a row; foreign key points to another table's primary key.
- Fact tables hold measurable events; dimension tables describe them.
- Know the grain before you sum anything.
