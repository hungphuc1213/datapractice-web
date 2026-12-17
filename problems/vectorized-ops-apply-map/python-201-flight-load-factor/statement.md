# Load Factor of Every Flight

> Topic: **Column Calculations & Conditional Logic** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **SkyRoute**, a (fictional) airline flying domestic and international routes from Vietnam. `flights` has one row per flight and `routes` describes each route. Revenue management tracks the **load factor**: the share of seats that were sold on each flight.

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

- `load_factor_pct` = `passengers / seats * 100`, rounded to **1 decimal**.
- Return every flight with `flight_id`, `route_code`, `passengers`, `seats`, `load_factor_pct`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `flight_id` | Flight ID |
| 2 | `route_code` | Route |
| 3 | `passengers` | Passengers |
| 4 | `seats` | Seats |
| 5 | `load_factor_pct` | Load factor in %, 1 decimal |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (24/24 rows)

| flight_id | route_code | passengers | seats | load_factor_pct |
|---|---|---|---|---|
| 500 | HAN-ICN | 150 | 180 | 83.3 |
| 501 | DAD-ICN | 0 | 189 | 0 |
| 502 | HAN-SGN | 70 | 78 | 89.7 |
| 503 | SGN-NRT | 0 | 70 | 0 |
| 504 | HAN-ICN | 90 | 180 | 50 |
| 505 | SGN-DAD | 70 | 70 | 100 |
| 506 | HAN-VCA | 100 | 220 | 45.5 |
| 507 | HAN-ICN | 120 | 189 | 63.5 |
| 508 | HAN-ICN | 0 | 220 | 0 |
| 509 | SGN-NRT | 70 | 100 | 70 |
| 510 | SGN-NRT | 169 | 189 | 89.4 |
| 511 | SGN-DAD | 87 | 100 | 87 |
| 512 | SGN-DAD | 169 | 220 | 76.8 |
| 513 | SGN-NRT | 97 | 180 | 53.9 |
| 514 | HAN-BKK | 178 | 274 | 65 |
| 515 | SGN-NRT | 0 | 100 | 0 |
| 516 | SGN-PQC | 122 | 180 | 67.8 |
| 517 | HAN-VCA | 45 | 70 | 64.3 |
| 518 | SGN-DAD | 144 | 274 | 52.6 |
| 519 | HAN-BKK | 0 | 189 | 0 |
| 520 | HAN-DAD | 35 | 70 | 50 |
| 521 | HAN-SGN | 68 | 70 | 97.1 |
| 522 | HAN-BKK | 175 | 189 | 92.6 |
| 523 | HAN-BKK | 43 | 70 | 61.4 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
