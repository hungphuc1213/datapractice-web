# Subscription vs One-Off Customers

> Topic: **Business Case Studies: EDA, Cohort & RFM** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Bloomly**, a (fictional) online flower shop in Vietnam selling bouquets and a monthly subscription box. `customers` holds accounts, `orders` the purchases and `events` the website tracking. Is the subscription box worth pushing? Compare customers who ever bought a subscription with the others.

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

- `segment` per customer: `'Subscriber'` when **any** of their orders has `is_subscription == True`, else `'One-off'`.
- Per segment: `customers`, `avg_orders` (orders per customer, 2 decimals), `avg_spend` (total spend per customer, 2 decimals), `median_spend` (median of per-customer spend, 2 decimals).
- Return `segment`, `customers`, `avg_orders`, `avg_spend`, `median_spend`, sorted by `segment`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `segment` | 'One-off' / 'Subscriber' |
| 2 | `customers` | Customers |
| 3 | `avg_orders` | Orders per customer |
| 4 | `avg_spend` | Mean spend per customer |
| 5 | `median_spend` | Median spend per customer |

**Sorting:** `segment` ascending. **Row order is checked.**

## Example output on the sample data (2/2 rows)

| segment | customers | avg_orders | avg_spend | median_spend |
|---|---|---|---|---|
| One-off | 9 | 3.11 | 143.63 | 140.79 |
| Subscriber | 3 | 1.67 | 230.67 | 154 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
