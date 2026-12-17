# Fare Tiers (np.select)

> Topic: **Column Calculations & Conditional Logic** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **SkyRoute**, a (fictional) airline flying domestic and international routes from Vietnam. `flights` has one row per flight and `routes` describes each route. Pricing wants each flight labelled by its average fare per passenger.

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

- `avg_fare` = `revenue_usd / passengers`, rounded to **2 decimals**; missing (NaN) when `passengers == 0`.
- `fare_tier` (checked in this order): `'No passengers'` when `passengers == 0`; `'Budget'` when `avg_fare < 80`; `'Standard'` when `avg_fare <= 150`; otherwise `'Premium'`. Use the **unrounded** average for the comparisons.
- Return every flight with `flight_id`, `passengers`, `avg_fare`, `fare_tier`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `flight_id` | Flight ID |
| 2 | `passengers` | Passengers |
| 3 | `avg_fare` | Revenue per passenger, 2 decimals (NaN when 0 passengers) |
| 4 | `fare_tier` | Tier label |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (24/24 rows)

| flight_id | passengers | avg_fare | fare_tier |
|---|---|---|---|
| 500 | 150 | 80 | Standard |
| 501 | 0 | NaN | No passengers |
| 502 | 70 | 80 | Standard |
| 503 | 0 | NaN | No passengers |
| 504 | 90 | 180 | Premium |
| 505 | 70 | 75 | Budget |
| 506 | 100 | 80 | Standard |
| 507 | 120 | 150 | Standard |
| 508 | 0 | NaN | No passengers |
| 509 | 70 | 247.5 | Premium |
| 510 | 169 | 63.55 | Budget |
| 511 | 87 | 70.41 | Budget |
| 512 | 169 | 198.44 | Premium |
| 513 | 97 | 249.74 | Premium |
| 514 | 178 | 172.32 | Premium |
| 515 | 0 | NaN | No passengers |
| 516 | 122 | 104.27 | Standard |
| 517 | 45 | 68.38 | Budget |
| 518 | 144 | 229.9 | Premium |
| 519 | 0 | NaN | No passengers |
| 520 | 35 | 175.13 | Premium |
| 521 | 68 | 145.09 | Standard |
| 522 | 175 | 151.38 | Premium |
| 523 | 43 | 159.73 | Premium |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
