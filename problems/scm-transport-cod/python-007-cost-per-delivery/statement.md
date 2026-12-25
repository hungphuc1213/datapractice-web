# The Real Cost of a Successful Delivery

> Topic: **Transport Cost and COD** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. A failed attempt costs almost as much as a successful one: the driver, the fuel and the time are already spent. Compare the hubs on what a **successful** delivery really costs.

## Data

**`routes`**

| Column | Type | Description |
|---|---|---|
| `route_id` | int | Route |
| `hub` | str | Hub |
| `route_cost` | int | Cost of the whole route (VND) |

**`stops`**

| Column | Type | Description |
|---|---|---|
| `route_id` | int | Route |
| `order_id` | int | Order; tried again on a later route after a failure |
| `attempt_no` | int | 1 = first attempt |
| `outcome` | str | 'delivered' or 'failed' |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(routes, stops):
    ...
```

## Requirements

- `orders` = distinct orders of the hub; `delivered_orders` = distinct orders delivered in the end.
- `first_attempt_pct` = orders delivered at attempt 1 / `orders` × 100, 2 decimals.
- `cost_per_delivery` = total `route_cost` of the hub / `delivered_orders`, 0 decimals. Each route is paid once, whatever its number of stops.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `hub` | Hub |
| 2 | `orders` | Orders handled |
| 3 | `delivered_orders` | Orders delivered |
| 4 | `first_attempt_pct` | First-attempt success (%) |
| 5 | `cost_per_delivery` | Cost per successful delivery (VND) |

**Sorting:** `cost_per_delivery` descending, then `hub` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| hub | orders | delivered_orders | first_attempt_pct | cost_per_delivery |
|---|---|---|---|---|
| Ha Noi | 23 | 21 | 65.22 | 109048 |
| Ho Chi Minh | 34 | 33 | 76.47 | 104848 |
| Da Nang | 25 | 23 | 72 | 74783 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
