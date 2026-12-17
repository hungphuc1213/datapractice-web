# Top-Selling Category of Each Seller (idxmax)

> Topic: **GroupBy & Aggregation** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopSphere**, a (fictional) online marketplace in Southeast Asia. `orders` has one row per order and `sellers` describes the shops selling on the platform. Category managers want to know each seller's main category by delivered revenue.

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

- Delivered orders only; revenue = sum of `gross_amount` per seller and category.
- For each seller keep the category with the highest revenue; on a tie keep the category that comes **first alphabetically**.
- Add `seller_name` from `sellers`. Sellers without delivered orders do not appear.
- Return `seller_id`, `seller_name`, `top_category`, `revenue` (2 decimals), sorted by `seller_id`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `seller_id` | Seller |
| 2 | `seller_name` | Shop name |
| 3 | `top_category` | Category with the highest revenue |
| 4 | `revenue` | Its revenue, 2 decimals |

**Sorting:** `seller_id` ascending. **Row order is checked.**

## Example output on the sample data (5/5 rows)

| seller_id | seller_name | top_category | revenue |
|---|---|---|---|
| 1 | Lumen Tech | Electronics | 277.76 |
| 2 | Urban Thread | Home | 123.18 |
| 3 | Casa Verde | Fashion | 187.83 |
| 4 | Glow Lab | Electronics | 508.49 |
| 5 | Page Turner | Home | 255.97 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
