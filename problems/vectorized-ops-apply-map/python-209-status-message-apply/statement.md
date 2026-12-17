# Build Passenger Status Messages (apply)

> Topic: **Column Calculations & Conditional Logic** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **SkyRoute**, a (fictional) airline flying domestic and international routes from Vietnam. `flights` has one row per flight and `routes` describes each route. The mobile app shows one short message per flight, built from several columns.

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

- `message` = `'Cancelled'` when `delay_min` is missing; `'Delayed <n> min'` when `delay_min > 0` (e.g. `'Delayed 25 min'`, `n` as a whole number); otherwise `'On time - <p> passengers'` (e.g. `'On time - 150 passengers'`).
- Return every flight with `flight_id`, `message`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `flight_id` | Flight ID |
| 2 | `message` | Message text |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (24/24 rows)

| flight_id | message |
|---|---|
| 500 | Delayed 15 min |
| 501 | Cancelled |
| 502 | Delayed 16 min |
| 503 | Delayed 61 min |
| 504 | Delayed 160 min |
| 505 | On time - 70 passengers |
| 506 | On time - 100 passengers |
| 507 | Delayed 45 min |
| 508 | Cancelled |
| 509 | Delayed 61 min |
| 510 | Delayed 130 min |
| 511 | Delayed 40 min |
| 512 | Delayed 95 min |
| 513 | On time - 97 passengers |
| 514 | Delayed 95 min |
| 515 | Cancelled |
| 516 | Delayed 25 min |
| 517 | Delayed 75 min |
| 518 | Delayed 8 min |
| 519 | Cancelled |
| 520 | On time - 35 passengers |
| 521 | Delayed 180 min |
| 522 | On time - 175 passengers |
| 523 | Delayed 130 min |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
