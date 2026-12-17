# Sellers With at Least 5 Delivered Orders (filter)

> Topic: **GroupBy & Aggregation** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopSphere**, a (fictional) online marketplace in Southeast Asia. `orders` has one row per order and `sellers` describes the shops selling on the platform. Average order values are only reported for sellers with enough history: at least 5 delivered orders.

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

- Only delivered orders.
- Keep the **orders** of sellers that have at least 5 delivered orders (`groupby(...).filter(...)`).
- Return those orders with `order_id`, `seller_id`, `gross_amount`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | Order |
| 2 | `seller_id` | Seller |
| 3 | `gross_amount` | Order amount |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (13/13 rows)

| order_id | seller_id | gross_amount |
|---|---|---|
| 9000 | 1 | 30 |
| 9001 | 1 | 30 |
| 9005 | 1 | 20.51 |
| 9006 | 5 | 70.94 |
| 9007 | 1 | 277.76 |
| 9008 | 5 | 196.6 |
| 9013 | 1 | 48.58 |
| 9014 | 5 | 106.61 |
| 9015 | 5 | 234.6 |
| 9016 | 5 | 38.39 |
| 9017 | 5 | 82.88 |
| 9018 | 5 | 68.26 |
| 9027 | 5 | 59.37 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
