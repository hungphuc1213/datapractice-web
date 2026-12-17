# Orders Above Their Category Average

> Topic: **GroupBy & Aggregation** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopSphere**, a (fictional) online marketplace in Southeast Asia. `orders` has one row per order and `sellers` describes the shops selling on the platform. The upsell team looks for delivered orders that are bigger than the average delivered order of their category.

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

- Delivered orders only.
- `category_avg` = mean `gross_amount` of delivered orders in the same category, rounded to **2 decimals**.
- Keep orders with `gross_amount` strictly greater than the **unrounded** category average.
- Return `order_id`, `category`, `gross_amount`, `category_avg`, sorted by `category`, then `gross_amount` from high to low, then `order_id`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | Order |
| 2 | `category` | Category |
| 3 | `gross_amount` | Order amount |
| 4 | `category_avg` | Category average, 2 decimals |

**Sorting:** `category` ascending, then `gross_amount` descending, then `order_id` ascending. **Row order is checked.**

## Example output on the sample data (11/11 rows)

| order_id | category | gross_amount | category_avg |
|---|---|---|---|
| 9017 | Beauty | 82.88 | 50 |
| 9006 | Beauty | 70.94 | 50 |
| 9026 | Books | 69.91 | 47.29 |
| 9023 | Books | 66.97 | 47.29 |
| 9011 | Books | 48.47 | 47.29 |
| 9020 | Electronics | 508.49 | 340.28 |
| 9019 | Fashion | 187.83 | 103.73 |
| 9004 | Fashion | 107.35 | 103.73 |
| 9014 | Fashion | 106.61 | 103.73 |
| 9008 | Home | 196.6 | 117.5 |
| 9028 | Home | 123.18 | 117.5 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
