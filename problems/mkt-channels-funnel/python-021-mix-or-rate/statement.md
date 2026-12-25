# Did the Conversion Fall, or Did the Mix Change?

> Topic: **Channels and Funnel** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. The conversion of the shop fell. The web team suspects a bug. The marketing team has just bought a lot of mobile traffic. Split the change between the two explanations.

## Data

**`visits`**

| Column | Type | Description |
|---|---|---|
| `period` | str | `before` or `after` |
| `device` | str | Device |
| `visits` | int | Visits |
| `orders` | int | Orders |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(visits):
    ...
```

## Requirements

- Share = visits of the device / visits of all devices in the same period. CVR = orders / visits.
- `mix_effect` = (share after − share before) × (CVR before − **total** CVR before).
- `rate_effect` = share **after** × (CVR after − CVR before).
- All values in percentage points, 3 decimals. Summed over the devices, both effects give the change of the total CVR.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `device` | Device |
| 2 | `cvr_before_pct` | Conversion before |
| 3 | `cvr_after_pct` | Conversion after |
| 4 | `mix_effect` | Change caused by the mix |
| 5 | `rate_effect` | Change caused by the rate |

**Sorting:** `device` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| device | cvr_before_pct | cvr_after_pct | mix_effect | rate_effect |
|---|---|---|---|---|
| Desktop | 3.992 | 4.473 | -0.295 | 0.122 |
| Mobile | 1.524 | 1.38 | -0.503 | -0.096 |
| Tablet | 2.639 | 2.302 | 0.013 | -0.027 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
