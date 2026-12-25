# Lead Time: P50 and P90

> Topic: **From Order to Delivery** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. The website promises "about 3 days". The average looks fine, but complaints come from the slowest orders. Operations wants the typical time (P50), the time that 9 orders out of 10 respect (P90), and where the time is spent.

## Data

**`shipments`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order |
| `region` | str | Region |
| `order_date` | datetime64 | Order day |
| `handover_date` | datetime64 | Day the warehouse gave it to the driver |
| `delivered_date` | datetime64 | Delivery day, empty while in transit |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(shipments):
    ...
```

## Requirements

- Keep only delivered orders. Lead time = `delivered_date` − `order_date`, in days.
- `p50_days` and `p90_days` = 50th and 90th percentile of the lead time (`quantile`, default interpolation), 1 decimal.
- `warehouse_share_pct` = total days between order and handover / total lead time days × 100, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `region` | Region |
| 2 | `delivered_orders` | Delivered orders |
| 3 | `p50_days` | Typical lead time |
| 4 | `p90_days` | 9 orders out of 10 arrive within |
| 5 | `warehouse_share_pct` | Share of the time spent in the warehouse (%) |

**Sorting:** `p90_days` descending, then `region` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| region | delivered_orders | p50_days | p90_days | warehouse_share_pct |
|---|---|---|---|---|
| North | 13 | 4 | 6.8 | 35.71 |
| Central | 20 | 4 | 6.2 | 20.93 |
| South | 11 | 4 | 5 | 23.91 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
