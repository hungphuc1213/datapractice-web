# Each Order's Share of Its Seller (transform)

> Topic: **GroupBy & Aggregation** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopSphere**, a (fictional) online marketplace in Southeast Asia. `orders` has one row per order and `sellers` describes the shops selling on the platform. To spot one-off big orders, analysts compare each delivered order with the total delivered amount of its seller.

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
- `seller_total` = sum of `gross_amount` of the seller's delivered orders (same value on every row of the seller), rounded to **2 decimals**.
- `share_pct` = `gross_amount / seller_total * 100` (unrounded total), rounded to **1 decimal**.
- Return one row per delivered order: `order_id`, `seller_id`, `gross_amount`, `seller_total`, `share_pct`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | Order |
| 2 | `seller_id` | Seller |
| 3 | `gross_amount` | Order amount |
| 4 | `seller_total` | Seller's delivered total |
| 5 | `share_pct` | Order share in % |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (22/22 rows)

| order_id | seller_id | gross_amount | seller_total | share_pct |
|---|---|---|---|---|
| 9000 | 1 | 30 | 406.85 | 7.4 |
| 9001 | 1 | 30 | 406.85 | 7.4 |
| 9004 | 2 | 107.35 | 279 | 38.5 |
| 9005 | 1 | 20.51 | 406.85 | 5 |
| 9006 | 5 | 70.94 | 857.65 | 8.3 |
| 9007 | 1 | 277.76 | 406.85 | 68.3 |
| 9008 | 5 | 196.6 | 857.65 | 22.9 |
| 9011 | 2 | 48.47 | 279 | 17.4 |
| 9013 | 1 | 48.58 | 406.85 | 11.9 |
| 9014 | 5 | 106.61 | 857.65 | 12.4 |
| 9015 | 5 | 234.6 | 857.65 | 27.4 |
| 9016 | 5 | 38.39 | 857.65 | 4.5 |
| 9017 | 5 | 82.88 | 857.65 | 9.7 |
| 9018 | 5 | 68.26 | 857.65 | 8 |
| 9019 | 3 | 187.83 | 374.26 | 50.2 |
| 9020 | 4 | 508.49 | 575.46 | 88.4 |
| 9023 | 4 | 66.97 | 575.46 | 11.6 |
| 9025 | 3 | 25.66 | 374.26 | 6.9 |
| 9026 | 3 | 69.91 | 374.26 | 18.7 |
| 9027 | 5 | 59.37 | 857.65 | 6.9 |
| 9028 | 2 | 123.18 | 279 | 44.2 |
| 9029 | 3 | 90.86 | 374.26 | 24.3 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
