# Seller Scorecard (Named Aggregation)

> Topic: **GroupBy & Aggregation** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopSphere**, a (fictional) online marketplace in Southeast Asia. `orders` has one row per order and `sellers` describes the shops selling on the platform. Account managers review one scorecard row per seller, built from all its orders.

This problem only uses the `orders` table.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order ID (unique) |
| `customer_id` | int | Customer ID |
| `seller_id` | int | Seller (`sellers.seller_id`) |
| `category` | str | Product category, e.g. `'Electronics'`, `'Fashion'`, `'Home'`, `'Beauty'`, `'Books'` |
| `order_date` | datetime64 | Order date |
| `items` | int | Number of items |
| `gross_amount` | float | Amount before discount (USD) |
| `discount` | float | Discount (USD); **missing (NaN)** when no voucher was used |
| `status` | str | `'delivered'`, `'cancelled'` or `'returned'` |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders):
    ...
```

## Requirements

- Per `seller_id`: `orders` = number of orders, `customers` = number of **distinct** customers, `avg_items` = mean of `items` rounded to **2 decimals**, `max_order` = largest `gross_amount`.
- All statuses count.
- Return `seller_id`, `orders`, `customers`, `avg_items`, `max_order`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `seller_id` | Seller |
| 2 | `orders` | Number of orders |
| 3 | `customers` | Distinct customers |
| 4 | `avg_items` | Average items, 2 decimals |
| 5 | `max_order` | Largest gross amount |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/5 rows)

| seller_id | orders | customers | avg_items | max_order |
|---|---|---|---|---|
| 1 | 6 | 6 | 2.5 | 338.65 |
| 2 | 7 | 7 | 3.57 | 249.46 |
| 3 | 5 | 5 | 3.2 | 187.83 |
| 4 | 2 | 2 | 5 | 508.49 |
| 5 | 10 | 7 | 3.3 | 239.17 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
