# The Midnight Census

> Topic: **Beds and Length of Stay** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. Every hospital counts its patients at midnight. The nurses did it by hand. Rebuild the count from the admission data for the first two weeks of June.

## Data

**`stays`**

| Column | Type | Description |
|---|---|---|
| `stay_id` | int | Stay |
| `ward` | str | Ward |
| `admitted_on` | datetime64 | Admission |
| `discharged_on` | datetime64 | Discharge, empty = still here |

**`wards`**

| Column | Type | Description |
|---|---|---|
| `ward` | str | Ward |
| `beds` | int | Beds |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(stays, wards):
    ...
```

## Requirements

- One row per ward and day from 2026-06-01 to 2026-06-14, also for days without admissions.
- `census` = patients in the ward at the **end** of the day: admitted on or before this day and not discharged by then. Someone discharged on this day is gone.
- `free_beds` = beds − census. It can be negative when patients lie in extra beds.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `ward` | Ward |
| 2 | `day` | Date |
| 3 | `admissions` | Admissions |
| 4 | `discharges` | Discharges |
| 5 | `census` | Patients at midnight |
| 6 | `free_beds` | Free beds |

**Sorting:** `ward`, then `day`. **Row order is checked.**

## Example output on the sample data (10/28 rows)

| ward | day | admissions | discharges | census | free_beds |
|---|---|---|---|---|---|
| Internal | 2026-06-01 | 3 | 4 | 10 | 20 |
| Internal | 2026-06-02 | 0 | 2 | 8 | 22 |
| Internal | 2026-06-03 | 3 | 2 | 9 | 21 |
| Internal | 2026-06-04 | 2 | 2 | 9 | 21 |
| Internal | 2026-06-05 | 0 | 0 | 9 | 21 |
| Internal | 2026-06-06 | 2 | 3 | 8 | 22 |
| Internal | 2026-06-07 | 1 | 1 | 8 | 22 |
| Internal | 2026-06-08 | 4 | 1 | 11 | 19 |
| Internal | 2026-06-09 | 3 | 1 | 13 | 17 |
| Internal | 2026-06-10 | 1 | 2 | 12 | 18 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
