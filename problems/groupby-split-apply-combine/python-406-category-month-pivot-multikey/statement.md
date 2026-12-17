# Revenue by Category and Month

> Topic: **GroupBy & Aggregation** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopSphere**, a (fictional) online marketplace in Southeast Asia. `orders` has one row per order and `sellers` describes the shops selling on the platform. Finance wants delivered net revenue per category and month. Net = gross minus discount, where a missing discount means no discount.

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
- `month` = order month as text `'YYYY-MM'`.
- `net_revenue` = sum of `gross_amount - discount` (missing discount = 0) per `category` and `month`, rounded to **2 decimals**.
- Return `category`, `month`, `net_revenue`, sorted by `category`, then `month`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `category` | Category |
| 2 | `month` | 'YYYY-MM' |
| 3 | `net_revenue` | Net delivered revenue, 2 decimals |

**Sorting:** `category`, then `month`, both ascending. **Row order is checked.**

## Example output on the sample data (10/10 rows)

| category | month | net_revenue |
|---|---|---|
| Beauty | 2026-04 | 91.45 |
| Beauty | 2026-05 | 96.11 |
| Books | 2026-04 | 125.12 |
| Books | 2026-05 | 120.13 |
| Electronics | 2026-04 | 437.66 |
| Electronics | 2026-05 | 508.49 |
| Fashion | 2026-04 | 217.36 |
| Fashion | 2026-05 | 273.12 |
| Home | 2026-04 | 346.83 |
| Home | 2026-05 | 98.54 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
