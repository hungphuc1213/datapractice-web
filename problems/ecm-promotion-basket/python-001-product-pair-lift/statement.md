# Which Products Sell Together?

> Topic: **Promotions and Market Basket** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. The merchandising team wants to build bundles. Milk appears with everything because milk is popular, so counting pairs is not enough. **Lift** removes that popularity effect.

## Data

**`order_items`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order |
| `product` | str | Product; the same product can appear twice in an order |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(order_items):
    ...
```

## Requirements

- Count each product **once per order**.
- One row per pair with `product_a` < `product_b` (alphabetical) bought together in **at least 3** orders.
- `confidence_pct` = P(b | a) = orders with both / orders with `product_a` × 100, 2 decimals.
- `lift` = P(a and b) / (P(a) × P(b)), 3 decimals, where P is a share of all orders.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_a` | First product |
| 2 | `product_b` | Second product |
| 3 | `orders_together` | Orders with both |
| 4 | `confidence_pct` | P(b | a) in % |
| 5 | `lift` | Above 1: bought together more than by chance |

**Sorting:** `lift` descending, then `product_a`, `product_b` A → Z. **Row order is checked.**

## Example output on the sample data (6/6 rows)

| product_a | product_b | orders_together | confidence_pct | lift |
|---|---|---|---|---|
| Coffee | Sugar | 9 | 64.29 | 1.342 |
| Bread | Sugar | 9 | 60 | 1.252 |
| Bread | Coffee | 5 | 33.33 | 1.143 |
| Coffee | Milk | 3 | 21.43 | 0.735 |
| Sugar | Tea | 3 | 13.04 | 0.482 |
| Milk | Sugar | 3 | 21.43 | 0.447 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
