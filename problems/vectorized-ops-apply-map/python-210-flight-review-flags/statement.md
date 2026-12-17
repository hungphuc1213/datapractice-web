# Flag Flights for Review

> Topic: **Column Calculations & Conditional Logic** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **SkyRoute**, a (fictional) airline flying domestic and international routes from Vietnam. `flights` has one row per flight and `routes` describes each route. Each Monday the network team reviews operated flights that look bad on one of three rules.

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

- Only operated flights (`passengers > 0`). Look up each flight's `region` from `routes` with `map`.
- `load_factor_pct` = `passengers / seats * 100`, rounded to **1 decimal** (compare with the unrounded value).
- `flag` (first matching rule wins): `'Long delay'` when `delay_min > 120`; `'Empty international'` when `region == 'International'` and load factor `< 60`; `'Empty domestic'` when `region == 'Domestic'` and load factor `< 50`.
- Return only flagged flights with `flight_id`, `route_code`, `region`, `load_factor_pct`, `delay_min`, `flag`, sorted by `flag`, then `flight_id`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `flight_id` | Flight ID |
| 2 | `route_code` | Route |
| 3 | `region` | Region of the route |
| 4 | `load_factor_pct` | Load factor %, 1 decimal |
| 5 | `delay_min` | Delay |
| 6 | `flag` | Rule that matched |

**Sorting:** `flag` ascending, then `flight_id` ascending. **Row order is checked.**

## Example output on the sample data (6/6 rows)

| flight_id | route_code | region | load_factor_pct | delay_min | flag |
|---|---|---|---|---|---|
| 506 | HAN-VCA | Domestic | 45.5 | 0 | Empty domestic |
| 513 | SGN-NRT | International | 53.9 | 0 | Empty international |
| 504 | HAN-ICN | International | 50 | 160 | Long delay |
| 510 | SGN-NRT | International | 89.4 | 130 | Long delay |
| 521 | HAN-SGN | Domestic | 97.1 | 180 | Long delay |
| 523 | HAN-BKK | International | 61.4 | 130 | Long delay |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
