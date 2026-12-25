# Simulating a Reorder Policy

> Topic: **Inventory Planning** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. Before changing the reorder points in the real warehouse, test them on 30 days of past demand. A simulation shows what would have happened, day by day.

## Data

**`demand`**

| Column | Type | Description |
|---|---|---|
| `sku` | str | Product |
| `day_no` | int | Day 1 to 30 |
| `units` | int | Units requested |

**`policy`**

| Column | Type | Description |
|---|---|---|
| `sku` | str | Product |
| `opening_stock` | int | Stock on the morning of day 1 |
| `reorder_point` | int | Reorder point |
| `order_quantity` | int | Units per order |
| `lead_time_days` | int | Lead time |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(demand, policy):
    ...
```

## Requirements

- Each day in this order: (1) receive the orders due today, (2) serve the demand from stock; what is missing is **lost**, (3) in the evening, if stock **+ units already on order** ≤ `reorder_point`, place one order. It arrives on day + `lead_time_days`, in the morning.
- `stockout_days` = days with lost units; `fill_rate_pct` = units served / units requested × 100, 2 decimals.
- `average_stock` = mean of the 30 evening stocks, 1 decimal. Orders still on the way on day 30 are counted in `orders`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `sku` | Product |
| 2 | `orders` | Orders placed |
| 3 | `stockout_days` | Days with a stockout |
| 4 | `lost_units` | Units lost |
| 5 | `fill_rate_pct` | Fill rate (%) |
| 6 | `average_stock` | Average evening stock |

**Sorting:** `sku` A → Z. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| sku | orders | stockout_days | lost_units | fill_rate_pct | average_stock |
|---|---|---|---|---|---|
| Coffee | 3 | 1 | 7 | 97.43 | 41.3 |
| Rice | 4 | 0 | 0 | 100 | 68.8 |
| Soap | 4 | 1 | 7 | 97.24 | 33.8 |
| Tea | 4 | 0 | 0 | 100 | 108.8 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
