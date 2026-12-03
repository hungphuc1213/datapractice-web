# A/B Test: Uplift and Two-Proportion z-test

> Topic: **Applied A/B Testing** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

**PayLite** (fictional) tested a new checkout page (B) against the current one (A). Report the conversion rates, the relative uplift and a two-proportion z-test.

## Data

**`ab_users`**

| Column | Type | Description |
|---|---|---|
| `user_id` | int | User ID |
| `variant` | str | `'A'` (control) or `'B'` (new checkout) |
| `converted` | int | 1 if the user paid, else 0 |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(ab_users):
    ...
```

## Requirements

- `cr_a`, `cr_b` = converted users / users of each variant.
- `uplift_pct` = (cr_b / cr_a − 1) × 100 (relative uplift, not percentage points).
- z = (cr_b − cr_a) / √(p̂ (1 − p̂) (1/n_A + 1/n_B)) with the **pooled** rate p̂ = all conversions / all users.
- `significant` = `'yes'` when |z| > 1.96. Round rates to **4**, uplift to **2**, z to **3** decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `users_a` | Users in A |
| 2 | `users_b` | Users in B |
| 3 | `cr_a` | Conversion rate of A, 4 decimals |
| 4 | `cr_b` | Conversion rate of B, 4 decimals |
| 5 | `uplift_pct` | Relative uplift of B over A in %, 2 decimals |
| 6 | `z_stat` | Pooled two-proportion z, 3 decimals |
| 7 | `significant` | `'yes'` or `'no'` |

**Sorting:** one row. **Row order is checked.**

## Example output on the sample data (1/1 rows)

| users_a | users_b | cr_a | cr_b | uplift_pct | z_stat | significant |
|---|---|---|---|---|---|---|
| 374 | 326 | 0.0695 | 0.1104 | 58.85 | 1.9 | no |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
