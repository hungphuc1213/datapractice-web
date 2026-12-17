# Label Flights: On-Time, Delayed or Cancelled

> Topic: **Column Calculations & Conditional Logic** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **SkyRoute**, a (fictional) airline flying domestic and international routes from Vietnam. `flights` has one row per flight and `routes` describes each route. The operations dashboard shows a status for every flight. A flight counts as on time when it arrives at most 15 minutes late.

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

- `status` = `'Cancelled'` when `delay_min` is missing, `'On time'` when `delay_min <= 15`, otherwise `'Delayed'`.
- Return every flight with `flight_id`, `delay_min`, `status`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `flight_id` | Flight ID |
| 2 | `delay_min` | Delay in minutes (NaN when cancelled) |
| 3 | `status` | 'On time' / 'Delayed' / 'Cancelled' |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (24/24 rows)

| flight_id | delay_min | status |
|---|---|---|
| 500 | 15 | On time |
| 501 | NaN | Cancelled |
| 502 | 16 | Delayed |
| 503 | 61 | Delayed |
| 504 | 160 | Delayed |
| 505 | -5 | On time |
| 506 | 0 | On time |
| 507 | 45 | Delayed |
| 508 | NaN | Cancelled |
| 509 | 61 | Delayed |
| 510 | 130 | Delayed |
| 511 | 40 | Delayed |
| 512 | 95 | Delayed |
| 513 | 0 | On time |
| 514 | 95 | Delayed |
| 515 | NaN | Cancelled |
| 516 | 25 | Delayed |
| 517 | 75 | Delayed |
| 518 | 8 | On time |
| 519 | NaN | Cancelled |
| 520 | -5 | On time |
| 521 | 180 | Delayed |
| 522 | -5 | On time |
| 523 | 130 | Delayed |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
