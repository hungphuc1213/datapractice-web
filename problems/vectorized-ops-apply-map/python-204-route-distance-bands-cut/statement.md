# Group Routes into Distance Bands (cut)

> Topic: **Column Calculations & Conditional Logic** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **SkyRoute**, a (fictional) airline flying domestic and international routes from Vietnam. `flights` has one row per flight and `routes` describes each route. Network planning groups routes by distance.

This problem only uses the `routes` table.

## Data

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
def solve(routes):
    ...
```

## Requirements

- `band`: `'Short'` for `distance_km < 800`, `'Medium'` for `800 <= distance_km < 2000`, `'Long'` for `distance_km >= 2000` (lower bound included, upper bound excluded).
- Return every route with `route_code`, `distance_km`, `band` (as text).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `route_code` | Route |
| 2 | `distance_km` | Distance in km |
| 3 | `band` | 'Short' / 'Medium' / 'Long' |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (10/10 rows)

| route_code | distance_km | band |
|---|---|---|
| HAN-SGN | 1160 | Medium |
| SGN-DAD | 610 | Short |
| HAN-DAD | 630 | Short |
| SGN-PQC | 300 | Short |
| HAN-BKK | 980 | Medium |
| SGN-SIN | 1090 | Medium |
| HAN-ICN | 2730 | Long |
| SGN-NRT | 4310 | Long |
| DAD-ICN | 2950 | Long |
| HAN-VCA | 800 | Medium |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
