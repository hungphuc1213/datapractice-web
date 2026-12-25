# Plan the Test Before You Start It

> Topic: **Marketing Experiments** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. Four ideas are waiting. For some of them the shop simply has too few visitors. Find out before the work begins.

## Data

**`plans`**

| Column | Type | Description |
|---|---|---|
| `experiment` | str | Experiment |
| `base_rate_pct` | float | Conversion today, in % |
| `min_effect_points` | float | Smallest effect worth finding, in percentage points |
| `visitors_per_day` | int | Visitors per day, both groups together |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(plans):
    ...
```

## Requirements

- `visitors_per_group` = 16 × p × (1 − p) / effect², with p and the effect as **fractions** (3% = 0.03), rounded **up**.
- `days_needed` = days until **both** groups are full, rounded up, and **at least 14** (two complete weeks).
- `feasible` = `yes` when at most 42 days are needed.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `experiment` | Experiment |
| 2 | `visitors_per_group` | Visitors per group |
| 3 | `days_needed` | Duration in days |
| 4 | `feasible` | yes or no |

**Sorting:** `experiment` A → Z. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| experiment | visitors_per_group | days_needed | feasible |
|---|---|---|---|
| Checkout text | 14992 | 14 | yes |
| Free gift | 7022 | 14 | yes |
| Homepage banner | 74556 | 100 | no |
| Product video | 4260 | 14 | yes |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
