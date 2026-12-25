# Which Machine Needs Service First?

> Topic: **Maintenance and Planning** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. Preventive maintenance follows running hours, not the calendar. Make the list for the maintenance team as of 30 June 2026.

## Data

**`machines`**

| Column | Type | Description |
|---|---|---|
| `machine` | str | Machine |
| `interval_hours` | int | Running hours allowed between two services |
| `hours_per_day` | int | Running hours per day |

**`jobs`**

| Column | Type | Description |
|---|---|---|
| `machine` | str | Machine |
| `job_date` | datetime64 | Date |
| `kind` | str | `service` or `repair` |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(machines, jobs):
    ...
```

## Requirements

- `last_service` = latest job of the kind `service`. A repair does not replace a service.
- `hours_since` = days from `last_service` to 2026-06-30 × `hours_per_day`. `used_pct` = hours / interval × 100, 1 decimal.
- `status`: hours at or above the interval → `Overdue`; at or above 80% → `Plan now`; otherwise `OK`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `machine` | Machine |
| 2 | `last_service` | Last service |
| 3 | `hours_since` | Running hours since |
| 4 | `used_pct` | Share of the interval |
| 5 | `status` | Overdue, Plan now or OK |

**Sorting:** `used_pct` descending, then `machine`. **Row order is checked.**

## Example output on the sample data (9/9 rows)

| machine | last_service | hours_since | used_pct | status |
|---|---|---|---|---|
| M06 | 2026-06-05 | 325 | 130 | Overdue |
| M09 | 2026-04-05 | 516 | 129 | Overdue |
| M01 | 2026-06-02 | 504 | 126 | Overdue |
| M05 | 2026-05-21 | 400 | 100 | Overdue |
| M02 | 2026-06-08 | 396 | 99 | Plan now |
| M07 | 2026-06-03 | 243 | 97.2 | Plan now |
| M08 | 2026-05-02 | 472 | 94.4 | Plan now |
| M03 | 2026-05-24 | 333 | 83.2 | Plan now |
| M04 | 2026-06-23 | 91 | 36.4 | OK |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
