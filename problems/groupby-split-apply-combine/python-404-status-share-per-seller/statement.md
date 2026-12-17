# Order Status Mix per Seller

> Topic: **GroupBy & Aggregation** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopSphere**, a (fictional) online marketplace in Southeast Asia. `orders` has one row per order and `sellers` describes the shops selling on the platform. Trust & safety watches the share of cancelled and returned orders of each seller.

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

- Per `seller_id`, the share of its orders in each status, in percent rounded to **1 decimal**.
- One row per seller with columns `seller_id`, `delivered_pct`, `cancelled_pct`, `returned_pct`; a status the seller never had gives **0**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `seller_id` | Seller |
| 2 | `delivered_pct` | % delivered |
| 3 | `cancelled_pct` | % cancelled |
| 4 | `returned_pct` | % returned |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/5 rows)

| seller_id | delivered_pct | cancelled_pct | returned_pct |
|---|---|---|---|
| 1 | 83.3 | 16.7 | 0 |
| 2 | 42.9 | 42.9 | 14.3 |
| 3 | 80 | 20 | 0 |
| 4 | 100 | 0 | 0 |
| 5 | 80 | 20 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
