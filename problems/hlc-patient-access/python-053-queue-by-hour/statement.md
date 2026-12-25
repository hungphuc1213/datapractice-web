# How a Queue Grows during the Morning

> Topic: **Appointments and Waiting Time** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. Over the whole day the outpatient clinic has enough doctors. Even so, the corridor is full at eleven o'clock. Follow the queue from hour to hour.

## Data

**`hours`**

| Column | Type | Description |
|---|---|---|
| `visit_date` | datetime64 | Date |
| `hour` | int | Hour, 9 = from 9:00 to 10:00 |
| `arrivals` | int | Patients who arrive |
| `doctors` | int | Doctors on duty |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(hours):
    ...
```

## Requirements

- A doctor treats 4 patients per hour. `capacity` = doctors × 4.
- `treated` = the smaller of (waiting from the hour before + arrivals) and capacity.
- `waiting_end` = patients still waiting at the end of the hour. Every day starts with an empty queue.
- `wait_estimate_min` = `waiting_end` / `capacity` × 60, 0 decimals: how long the last patient in the queue still waits.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `visit_date` | Date |
| 2 | `hour` | Hour |
| 3 | `arrivals` | Arrivals |
| 4 | `capacity` | Patients that can be treated |
| 5 | `treated` | Patients treated |
| 6 | `waiting_end` | Still waiting |
| 7 | `wait_estimate_min` | Estimated wait of the last patient |

**Sorting:** `visit_date`, then `hour`. **Row order is checked.**

## Example output on the sample data (10/52 rows)

| visit_date | hour | arrivals | capacity | treated | waiting_end | wait_estimate_min |
|---|---|---|---|---|---|---|
| 2026-06-01 | 7 | 9 | 12 | 9 | 0 | 0 |
| 2026-06-01 | 8 | 17 | 12 | 12 | 5 | 25 |
| 2026-06-01 | 9 | 15 | 12 | 12 | 8 | 40 |
| 2026-06-01 | 10 | 13 | 12 | 12 | 9 | 45 |
| 2026-06-01 | 11 | 9 | 12 | 12 | 6 | 30 |
| 2026-06-01 | 12 | 6 | 8 | 8 | 4 | 30 |
| 2026-06-01 | 13 | 9 | 12 | 12 | 1 | 5 |
| 2026-06-01 | 14 | 12 | 12 | 12 | 1 | 5 |
| 2026-06-01 | 15 | 11 | 12 | 12 | 0 | 0 |
| 2026-06-01 | 16 | 7 | 12 | 7 | 0 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
