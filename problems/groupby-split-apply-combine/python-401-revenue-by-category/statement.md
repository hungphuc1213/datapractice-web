# Delivered Revenue by Category

> Topic: **GroupBy & Aggregation** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopSphere**, a (fictional) online marketplace in Southeast Asia. `orders` has one row per order and `sellers` describes the shops selling on the platform. The category team wants delivered revenue per category.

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

- Only `status == 'delivered'`.
- Revenue = `gross_amount` summed per `category`, rounded to **2 decimals**.
- Return `category`, `revenue` sorted by `revenue` from high to low.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `category` | Category |
| 2 | `revenue` | Delivered gross amount, 2 decimals |

**Sorting:** `revenue` descending. **Row order is checked.**

## Example output on the sample data (5/5 rows)

| category | revenue |
|---|---|
| Electronics | 1020.85 |
| Fashion | 518.63 |
| Home | 470.01 |
| Books | 283.74 |
| Beauty | 199.99 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
