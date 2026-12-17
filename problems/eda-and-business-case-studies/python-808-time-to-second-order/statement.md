# Time to Second Order

> Topic: **Business Case Studies: EDA, Cohort & RFM** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Bloomly**, a (fictional) online flower shop in Vietnam selling bouquets and a monthly subscription box. `customers` holds accounts, `orders` the purchases and `events` the website tracking. A key loyalty metric is how many days customers take to place a second order.

This problem only uses the `orders` table.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order ID (unique) |
| `customer_id` | int | Customer (`customers.customer_id`) |
| `order_date` | datetime64 | Order date |
| `amount_usd` | float | Order amount (USD) |
| `is_subscription` | bool | `True` for a monthly flower subscription box |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders):
    ...
```

## Requirements

- Order each customer's orders by `order_date`, then `order_id`.
- `days_to_second` = days between the 1st and 2nd order; only customers with at least 2 orders.
- `bucket`: `'0-14'` (<= 14 days), `'15-30'` (<= 30), `'31+'`.
- Return `customer_id`, `first_order`, `second_order` (`'YYYY-MM-DD'`), `days_to_second`, `bucket`, sorted by `customer_id`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer_id` | Customer |
| 2 | `first_order` | Date of 1st order |
| 3 | `second_order` | Date of 2nd order |
| 4 | `days_to_second` | Days between them |
| 5 | `bucket` | '0-14' / '15-30' / '31+' |

**Sorting:** `customer_id` ascending. **Row order is checked.**

## Example output on the sample data (9/9 rows)

| customer_id | first_order | second_order | days_to_second | bucket |
|---|---|---|---|---|
| 500 | 2026-06-30 | 2026-07-25 | 25 | 15-30 |
| 501 | 2026-03-03 | 2026-03-30 | 27 | 15-30 |
| 502 | 2026-02-22 | 2026-03-10 | 16 | 15-30 |
| 506 | 2026-05-06 | 2026-06-04 | 29 | 15-30 |
| 507 | 2026-02-09 | 2026-03-14 | 33 | 31+ |
| 513 | 2026-03-01 | 2026-04-10 | 40 | 31+ |
| 514 | 2026-02-22 | 2026-03-08 | 14 | 0-14 |
| 515 | 2026-05-12 | 2026-06-01 | 20 | 15-30 |
| 517 | 2026-02-25 | 2026-03-21 | 24 | 15-30 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
