# Load-Factor Quartiles (qcut)

> Topic: **Column Calculations & Conditional Logic** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **SkyRoute**, a (fictional) airline flying domestic and international routes from Vietnam. `flights` has one row per flight and `routes` describes each route. Revenue management splits the operated flights into four equal-size groups by load factor.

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

- Only operated flights (`passengers > 0`).
- `load_factor` = `passengers / seats` (not rounded).
- `quartile` = `'Q1'` (lowest 25%) … `'Q4'` (highest 25%), computed with `pd.qcut` on the load factor **ranked with ties broken by `flight_id`**: `load_factor.rank(method='first')` after sorting the flights by `flight_id`.
- Return `flight_id`, `load_factor` rounded to **3 decimals**, `quartile` (text).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `flight_id` | Flight ID |
| 2 | `load_factor` | passengers / seats, 3 decimals |
| 3 | `quartile` | 'Q1' … 'Q4' |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (19/19 rows)

| flight_id | load_factor | quartile |
|---|---|---|
| 500 | 0.833 | Q3 |
| 502 | 0.897 | Q4 |
| 504 | 0.5 | Q1 |
| 505 | 1 | Q4 |
| 506 | 0.455 | Q1 |
| 507 | 0.635 | Q2 |
| 509 | 0.7 | Q3 |
| 510 | 0.894 | Q4 |
| 511 | 0.87 | Q3 |
| 512 | 0.768 | Q3 |
| 513 | 0.539 | Q1 |
| 514 | 0.65 | Q2 |
| 516 | 0.678 | Q2 |
| 517 | 0.643 | Q2 |
| 518 | 0.526 | Q1 |
| 520 | 0.5 | Q1 |
| 521 | 0.971 | Q4 |
| 522 | 0.926 | Q4 |
| 523 | 0.614 | Q2 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
