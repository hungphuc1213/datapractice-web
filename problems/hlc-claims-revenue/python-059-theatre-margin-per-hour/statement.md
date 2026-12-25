# Margin per Theatre Hour

> Topic: **Insurance Claims and Revenue** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. The operating theatre is the bottleneck of planned surgery. Management wants more spine operations because each one earns the most. Check that against the time it needs. (Emergencies and medical priority are planned separately and are not part of this data.)

## Data

**`procedures`**

| Column | Type | Description |
|---|---|---|
| `procedure` | str | Planned operation |
| `payment` | int | Payment per case (thousand VND) |
| `variable_cost` | int | Implants, drugs and material per case (thousand VND) |
| `theatre_min` | int | Minutes in the theatre |
| `waiting_patients` | int | Patients on the waiting list |

**`theatre`**

| Column | Type | Description |
|---|---|---|
| `hours_available` | int | Theatre hours for planned surgery |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(procedures, theatre):
    ...
```

## Requirements

- `margin` = payment − variable cost per case. `margin_per_hour` = margin / (minutes / 60), 0 decimals.
- Fill the available hours in the order of the unrounded margin per hour, from high to low. Each procedure gets as many **whole** cases as the waiting list and the remaining minutes allow. A procedure that does not fit gets 0, and the next one is still checked.
- `total_margin` = cases × margin.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `procedure` | Operation |
| 2 | `margin` | Margin per case |
| 3 | `margin_per_hour` | Margin per theatre hour |
| 4 | `cases` | Planned cases |
| 5 | `total_margin` | Total margin |

**Sorting:** `margin_per_hour` descending, then `procedure`. **Row order is checked.**

## Example output on the sample data (5/5 rows)

| procedure | margin | margin_per_hour | cases | total_margin |
|---|---|---|---|---|
| Cataract | 5988 | 11976 | 53 | 317364 |
| Knee arthroscopy | 11688 | 11688 | 50 | 584400 |
| Spine surgery | 41361 | 10340 | 8 | 330888 |
| Hip replacement | 24726 | 9890 | 1 | 24726 |
| Hernia | 7502 | 6002 | 0 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
