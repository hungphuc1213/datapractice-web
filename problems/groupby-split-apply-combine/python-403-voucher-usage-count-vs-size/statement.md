# Voucher Usage Rate: count vs size

> Topic: **GroupBy & Aggregation** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopSphere**, a (fictional) online marketplace in Southeast Asia. `orders` has one row per order and `sellers` describes the shops selling on the platform. Marketing wants to know how often each category uses vouchers. `discount` is missing when no voucher was used.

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

- Per `category`: `orders` = all orders (`size`), `voucher_orders` = orders with a non-missing `discount` (`count`), `voucher_rate_pct` = `voucher_orders / orders * 100` rounded to **1 decimal**.
- Return `category`, `orders`, `voucher_orders`, `voucher_rate_pct`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `category` | Category |
| 2 | `orders` | All orders |
| 3 | `voucher_orders` | Orders with a discount |
| 4 | `voucher_rate_pct` | Share in %, 1 decimal |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/5 rows)

| category | orders | voucher_orders | voucher_rate_pct |
|---|---|---|---|
| Beauty | 5 | 2 | 40 |
| Books | 7 | 5 | 71.4 |
| Electronics | 5 | 2 | 40 |
| Fashion | 7 | 4 | 57.1 |
| Home | 6 | 3 | 50 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
