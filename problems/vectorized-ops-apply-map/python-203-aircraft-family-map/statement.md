# Map Aircraft to Manufacturer

> Topic: **Column Calculations & Conditional Logic** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **SkyRoute**, a (fictional) airline flying domestic and international routes from Vietnam. `flights` has one row per flight and `routes` describes each route. Engineering reports are grouped by manufacturer. Map every aircraft code to its manufacturer.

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

- Mapping: `'A320'`, `'A321'` → `'Airbus'`; `'B737'`, `'B787'` → `'Boeing'`; `'ATR72'` → `'ATR'`; `'E190'` → `'Embraer'`.
- Any other code (e.g. a leased aircraft) → `'Other'`.
- Return every flight with `flight_id`, `aircraft`, `manufacturer`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `flight_id` | Flight ID |
| 2 | `aircraft` | Aircraft code |
| 3 | `manufacturer` | Manufacturer or 'Other' |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (24/24 rows)

| flight_id | aircraft | manufacturer |
|---|---|---|
| 500 | A320 | Airbus |
| 501 | B737 | Boeing |
| 502 | Q400 | Other |
| 503 | ATR72 | ATR |
| 504 | A320 | Airbus |
| 505 | ATR72 | ATR |
| 506 | A321 | Airbus |
| 507 | B737 | Boeing |
| 508 | A321 | Airbus |
| 509 | E190 | Embraer |
| 510 | B737 | Boeing |
| 511 | E190 | Embraer |
| 512 | A321 | Airbus |
| 513 | A320 | Airbus |
| 514 | B787 | Boeing |
| 515 | E190 | Embraer |
| 516 | A320 | Airbus |
| 517 | ATR72 | ATR |
| 518 | B787 | Boeing |
| 519 | B737 | Boeing |
| 520 | ATR72 | ATR |
| 521 | ATR72 | ATR |
| 522 | B737 | Boeing |
| 523 | ATR72 | ATR |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
