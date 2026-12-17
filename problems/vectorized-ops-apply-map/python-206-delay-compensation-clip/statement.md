# Cap Delay Compensation (clip)

> Topic: **Column Calculations & Conditional Logic** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **SkyRoute**, a (fictional) airline flying domestic and international routes from Vietnam. `flights` has one row per flight and `routes` describes each route. SkyRoute pays a voucher per passenger for long delays: 2 USD for every minute beyond the first 60 minutes, capped at 200 USD. A cancelled flight always gets the maximum.

This problem only uses the `flights` table.

## Data

**`flights`**

| Column | Type | Description |
|---|---|---|
| `flight_id` | int | Flight ID (unique) |
| `route_code` | str | Route (`routes.route_code`) |
| `flight_date` | datetime64 | Departure date |
| `aircraft` | str | Aircraft type code, e.g. `'A320'`, `'B737'`, `'ATR72'` |
| `seats` | int | Seats on the aircraft |
| `passengers` | int | Passengers on board (`0` for a cancelled flight) |
| `revenue_usd` | float | Ticket revenue in USD (`0` for a cancelled flight) |
| `delay_min` | int | Arrival delay in minutes (negative = early); **missing (NaN)** when the flight was cancelled |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(flights):
    ...
```

## Requirements

- `voucher_usd` = `(delay_min - 60) * 2`, limited to the range **0 to 200** (no negative vouchers).
- Cancelled flights (`delay_min` missing) get **200**.
- Return every flight with `flight_id`, `delay_min`, `voucher_usd`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `flight_id` | Flight ID |
| 2 | `delay_min` | Delay (NaN when cancelled) |
| 3 | `voucher_usd` | Voucher per passenger, 0-200 |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (24/24 rows)

| flight_id | delay_min | voucher_usd |
|---|---|---|
| 500 | 15 | 0 |
| 501 | NaN | 200 |
| 502 | 16 | 0 |
| 503 | 61 | 2 |
| 504 | 160 | 200 |
| 505 | -5 | 0 |
| 506 | 0 | 0 |
| 507 | 45 | 0 |
| 508 | NaN | 200 |
| 509 | 61 | 2 |
| 510 | 130 | 140 |
| 511 | 40 | 0 |
| 512 | 95 | 70 |
| 513 | 0 | 0 |
| 514 | 95 | 70 |
| 515 | NaN | 200 |
| 516 | 25 | 0 |
| 517 | 75 | 30 |
| 518 | 8 | 0 |
| 519 | NaN | 200 |
| 520 | -5 | 0 |
| 521 | 180 | 200 |
| 522 | -5 | 0 |
| 523 | 130 | 140 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
