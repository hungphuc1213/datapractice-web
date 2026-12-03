# Performance Report by Seller Tier

> Topic: **Master GroupBy & Aggregation** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopSphere**, a (fictional) online marketplace in Southeast Asia. `orders` has one row per order and `sellers` describes the shops selling on the platform. Leadership compares the three seller tiers on one table.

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

**`sellers`**

| Column | Type | Description |
|---|---|---|
| `seller_id` | int | Seller ID (unique) |
| `seller_name` | str | Shop name |
| `country` | str | Seller country |
| `joined_date` | datetime64 | Date the seller joined |
| `tier` | str | `'Mall'`, `'Preferred'` or `'Standard'` |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders, sellers):
    ...
```

## Requirements

- Add each order's `tier` from `sellers` (with `map`).
- Per `tier`: `sellers` = distinct sellers with at least one order, `orders` = all orders, `cancel_rate_pct` = cancelled orders / all orders * 100 (1 decimal),
  `delivered_net` = sum of `gross_amount - discount` (missing discount = 0) over delivered orders (2 decimals), `net_per_seller` = `delivered_net / sellers` (2 decimals, from the unrounded total).
- Return `tier`, `sellers`, `orders`, `cancel_rate_pct`, `delivered_net`, `net_per_seller`, sorted by `net_per_seller` from high to low.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `tier` | Seller tier |
| 2 | `sellers` | Active sellers |
| 3 | `orders` | All orders |
| 4 | `cancel_rate_pct` | Cancelled share %, 1 decimal |
| 5 | `delivered_net` | Delivered net revenue |
| 6 | `net_per_seller` | Net revenue per active seller |

**Sorting:** `net_per_seller` descending. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| tier | sellers | orders | cancel_rate_pct | delivered_net | net_per_seller |
|---|---|---|---|---|---|
| Mall | 1 | 10 | 20 | 762.47 | 762.47 |
| Standard | 3 | 13 | 15.4 | 1305.25 | 435.08 |
| Preferred | 1 | 7 | 42.9 | 247.09 | 247.09 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
