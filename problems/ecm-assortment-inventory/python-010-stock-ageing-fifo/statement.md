# How Old Is the Stock? (FIFO)

> Topic: **Assortment and Stock** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. Finance must write down old stock. The system knows when goods arrived and how many units were sold, but not which ones are left. With FIFO (first in, first out), the oldest units leave first.

## Data

**`receipts`**

| Column | Type | Description |
|---|---|---|
| `sku` | str | Product |
| `received_date` | datetime64 | Day received (rows are not sorted) |
| `units` | int | Units received |

**`sales`**

| Column | Type | Description |
|---|---|---|
| `sku` | str | Product |
| `units_sold` | int | Units sold from 1 January to 30 June 2026 |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(receipts, sales):
    ...
```

## Requirements

- The units sold come from the **oldest** receipts first. There was no stock before 1 January.
- Age on **30 June 2026**: `age_0_60` (≤ 60 days), `age_61_120` (61 to 120), `age_over_120` (more than 120). All in units.
- `old_stock_pct` = `age_over_120` / `stock_units` × 100, 2 decimals; `NaN` when no stock is left. Keep that product in the result.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `sku` | Product |
| 2 | `stock_units` | Units left |
| 3 | `age_0_60` | 0 to 60 days |
| 4 | `age_61_120` | 61 to 120 days |
| 5 | `age_over_120` | More than 120 days |
| 6 | `old_stock_pct` | % older than 120 days |

**Sorting:** `sku` A → Z. **Row order is checked.**

## Example output on the sample data (5/5 rows)

| sku | stock_units | age_0_60 | age_61_120 | age_over_120 | old_stock_pct |
|---|---|---|---|---|---|
| SKU-01 | 0 | 0 | 0 | 0 |  |
| SKU-02 | 88 | 83 | 5 | 0 | 0 |
| SKU-03 | 223 | 134 | 0 | 89 | 39.91 |
| SKU-04 | 413 | 218 | 83 | 112 | 27.12 |
| SKU-05 | 194 | 194 | 0 | 0 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
