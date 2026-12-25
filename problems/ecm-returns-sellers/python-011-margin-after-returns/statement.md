# Margin After Returns

> Topic: **Returns and Seller Quality** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. A best-seller with many returns can earn less than a modest product that stays with the customer. Compute what each product really leaves.

## Data

**`order_items`**

| Column | Type | Description |
|---|---|---|
| `item_id` | int | Item sold |
| `product` | str | Product |
| `price` | int | Price paid (VND) |
| `unit_cost` | int | Cost of the item |
| `shipping_cost` | int | Outbound shipping |

**`returns`**

| Column | Type | Description |
|---|---|---|
| `item_id` | int | Item returned |
| `return_cost` | int | Shipping back and inspection |
| `resellable` | str | 'yes' = back on the shelf, 'no' = lost |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(order_items, returns):
    ...
```

## Requirements

- `margin_before` = sum of price − cost − shipping, as if nothing came back.
- A returned item is refunded in full, so it brings no revenue. It costs `shipping_cost` + `return_cost`, plus `unit_cost` **only when it cannot be resold**.
- `margin_after` = sum with that rule. `return_rate_pct` = returned / sold items × 100, 2 decimals. `profit_per_item` = `margin_after` / items sold, 0 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product` | Product |
| 2 | `items` | Items sold |
| 3 | `return_rate_pct` | Return rate (%) |
| 4 | `margin_before` | Margin before returns (VND) |
| 5 | `margin_after` | Margin after returns (VND) |
| 6 | `profit_per_item` | Per item sold (VND) |

**Sorting:** `profit_per_item` ascending (worst first), then `product` A → Z. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| product | items | return_rate_pct | margin_before | margin_after | profit_per_item |
|---|---|---|---|---|---|
| Dress | 21 | 38.1 | 2835000 | 795000 | 37857 |
| T-shirt | 17 | 0 | 748000 | 748000 | 44000 |
| Jacket | 23 | 26.09 | 7728000 | 3026000 | 131565 |
| Shoes | 17 | 23.53 | 4624000 | 3316000 | 195059 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
