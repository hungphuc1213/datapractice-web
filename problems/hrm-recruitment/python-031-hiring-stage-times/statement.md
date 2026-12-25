# Where Do Candidates Wait?

> Topic: **Recruitment Analytics** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. Good candidates accept other offers while they wait. Find the step of the hiring process that takes the longest.

## Data

**`stage_log`**

| Column | Type | Description |
|---|---|---|
| `application_id` | int | Application |
| `stage` | str | Applied, Screened, Interviewed, Offered or Accepted |
| `reached_on` | datetime64 | Day the stage was reached (rows are not sorted) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(stage_log):
    ...
```

## Requirements

- Four rows, in process order: `Applied → Screened`, `Screened → Interviewed`, `Interviewed → Offered`, `Offered → Accepted`.
- `candidates` = applications that reached the **second** stage. `pass_rate_pct` = candidates / applications that reached the **first** stage of the step × 100, 1 decimal.
- `median_days` = median time between both stages. `over_14_days` = candidates who waited more than 14 days.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `step` | Step |
| 2 | `candidates` | Candidates who passed |
| 3 | `pass_rate_pct` | Pass rate |
| 4 | `median_days` | Median days |
| 5 | `over_14_days` | Waited over 14 days |

**Sorting:** process order. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| step | candidates | pass_rate_pct | median_days | over_14_days |
|---|---|---|---|---|
| Applied → Screened | 24 | 88.9 | 3.5 | 2 |
| Screened → Interviewed | 17 | 70.8 | 13 | 5 |
| Interviewed → Offered | 12 | 70.6 | 5.5 | 0 |
| Offered → Accepted | 9 | 75 | 3 | 2 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
