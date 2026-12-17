# Find Technicians With Electrical Skills

> Topic: **Data Cleaning with pandas** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **QuickFix**, a (fictional) home-repair service in Vietnam. Bookings come from the app, the hotline and partner shops, and nobody validated the input. `bookings` has one row per booking and `technicians` lists the repair staff. An urgent electrical job needs a list of technicians who have the skill **electrical**, plus how many skills each has.

This problem only uses the `technicians` table.

## Data

**`technicians`**

| Column | Type | Description |
|---|---|---|
| `technician_id` | int | Technician ID (unique) |
| `full_name` | str | Full name |
| `skills` | str | Skills separated by `;` or `,` with random spaces, e.g. `'plumbing; Electrical ,ac'`; may be missing |
| `hired_on` | datetime64 | Hiring date |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(technicians):
    ...
```

## Requirements

- Split `skills` on `;` or `,`, strip spaces and lower-case each skill; empty pieces are ignored.
- Keep technicians whose skill list contains exactly `'electrical'` (`'electrician-helper'` does **not** count).
- `skill_count` = number of non-empty skills.
- Return `technician_id`, `full_name`, `skill_count`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `technician_id` | Technician ID |
| 2 | `full_name` | Name |
| 3 | `skill_count` | Number of skills |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (2/2 rows)

| technician_id | full_name | skill_count |
|---|---|---|
| 1 | Dang Quoc Huy | 3 |
| 3 | Bui Lan Anh | 1 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
