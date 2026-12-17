# Revenue per Available Seat-km (RASK)

> Topic: **Column Calculations & Conditional Logic** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **SkyRoute**, a (fictional) airline flying domestic and international routes from Vietnam. `flights` has one row per flight and `routes` describes each route. Airlines compare flights with **RASK**: revenue per available seat-kilometre.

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

**`routes`**

| Column | Type | Description |
|---|---|---|
| `route_code` | str | Route code (unique), e.g. `'HAN-SGN'` |
| `origin` | str | Origin airport code |
| `destination` | str | Destination airport code |
| `distance_km` | int | Great-circle distance in km |
| `region` | str | `'Domestic'` or `'International'` |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(flights, routes):
    ...
```

## Requirements

- Look up each flight's `distance_km` from `routes` (use `map` with a Series indexed by `route_code`; every flight's route exists).
- `rask_cents` = `revenue_usd * 100 / (seats * distance_km)`, rounded to **2 decimals**.
- Return every flight with `flight_id`, `route_code`, `distance_km`, `rask_cents`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `flight_id` | Flight ID |
| 2 | `route_code` | Route |
| 3 | `distance_km` | Route distance |
| 4 | `rask_cents` | Revenue per seat-km in US cents, 2 decimals |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (24/24 rows)

| flight_id | route_code | distance_km | rask_cents |
|---|---|---|---|
| 500 | HAN-ICN | 2730 | 2.44 |
| 501 | DAD-ICN | 2950 | 0 |
| 502 | HAN-SGN | 1160 | 6.19 |
| 503 | SGN-NRT | 4310 | 0 |
| 504 | HAN-ICN | 2730 | 3.3 |
| 505 | SGN-DAD | 610 | 12.3 |
| 506 | HAN-VCA | 800 | 4.55 |
| 507 | HAN-ICN | 2730 | 3.49 |
| 508 | HAN-ICN | 2730 | 0 |
| 509 | SGN-NRT | 4310 | 4.02 |
| 510 | SGN-NRT | 4310 | 1.32 |
| 511 | SGN-DAD | 610 | 10.04 |
| 512 | SGN-DAD | 610 | 24.99 |
| 513 | SGN-NRT | 4310 | 3.12 |
| 514 | HAN-BKK | 980 | 11.42 |
| 515 | SGN-NRT | 4310 | 0 |
| 516 | SGN-PQC | 300 | 23.56 |
| 517 | HAN-VCA | 800 | 5.49 |
| 518 | SGN-DAD | 610 | 19.81 |
| 519 | HAN-BKK | 980 | 0 |
| 520 | HAN-DAD | 630 | 13.9 |
| 521 | HAN-SGN | 1160 | 12.15 |
| 522 | HAN-BKK | 980 | 14.3 |
| 523 | HAN-BKK | 980 | 10.01 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
