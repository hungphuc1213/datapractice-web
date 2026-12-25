# Ready to Go Home, Still in Bed

> Topic: **Beds and Length of Stay** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. New patients wait for a bed while others are healthy enough to go home. Find the reason that blocks the most bed days. It may not be the most frequent one.

## Data

**`discharges`**

| Column | Type | Description |
|---|---|---|
| `stay_id` | int | Stay |
| `ward` | str | Ward |
| `ready_on` | datetime64 | Day the doctor allowed the discharge |
| `left_on` | datetime64 | Day the patient left |
| `reason` | str | Reason for the delay, empty when there was none |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(discharges):
    ...
```

## Requirements

- Delay = days from `ready_on` to `left_on`. Use delayed patients only (at least 1 day).
- `avg_delay` = average delay per patient, 1 decimal.
- `share_pct` = share of all blocked days, 1 decimal.
- `beds_blocked` = blocked days / 30, 2 decimals: how many beds were blocked on an average day of June.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `reason` | Reason |
| 2 | `patients` | Delayed patients |
| 3 | `blocked_days` | Bed days blocked |
| 4 | `avg_delay` | Average delay in days |
| 5 | `share_pct` | Share of the blocked days |
| 6 | `beds_blocked` | Beds blocked on an average day |

**Sorting:** `blocked_days` descending, then `reason`. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| reason | patients | blocked_days | avg_delay | share_pct | beds_blocked |
|---|---|---|---|---|---|
| Nursing home place | 4 | 18 | 4.5 | 31.6 | 0.6 |
| Family not ready | 7 | 14 | 2 | 24.6 | 0.47 |
| Waiting for papers | 6 | 14 | 2.3 | 24.6 | 0.47 |
| Transport | 7 | 11 | 1.6 | 19.3 | 0.37 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
