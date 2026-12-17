# Multi-Cup Orders in Early February

> Topic: **pandas Basics: Select, Filter & Sort** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **BrewHaven**, a (fictional) chain of four coffee shops. The `menu_items` table is the menu and `orders` holds one row per ordered item. The payments team audits orders of **2 or more** cups paid by card or mobile during the first two weeks of February 2026.

This problem only uses the `orders` table.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order line ID (unique) |
| `store_id` | int | Store (1-4) |
| `item_id` | int | Item ordered (`menu_items.item_id`) |
| `quantity` | int | Cups / pieces, always >= 1 |
| `order_date` | datetime64 | Order date |
| `payment_method` | str | `'card'`, `'cash'` or `'mobile'` |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders):
    ...
```

## Requirements

- `order_date` from **2026-02-01 to 2026-02-14, both days included**.
- `quantity >= 2`.
- `payment_method` is `'card'` or `'mobile'`.
- Return `order_id`, `order_date`, `store_id`, `quantity`, `payment_method`, sorted by `order_date`, then `order_id`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | Order ID |
| 2 | `order_date` | Order date |
| 3 | `store_id` | Store |
| 4 | `quantity` | Quantity |
| 5 | `payment_method` | Payment method |

**Sorting:** `order_date` ascending, then `order_id` ascending. **Row order is checked.**

## Example output on the sample data (5/5 rows)

| order_id | order_date | store_id | quantity | payment_method |
|---|---|---|---|---|
| 2001 | 2026-02-01 | 1 | 2 | card |
| 1011 | 2026-02-05 | 1 | 2 | mobile |
| 1013 | 2026-02-12 | 2 | 3 | card |
| 1018 | 2026-02-12 | 3 | 5 | card |
| 2002 | 2026-02-14 | 2 | 3 | mobile |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
