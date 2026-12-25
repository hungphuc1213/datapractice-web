# Add Beds or Shorten the Stay?

> Topic: **Beds and Length of Stay** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. Management has money for a few more beds. In some wards the beds would also be enough if patients did not wait for papers and could leave earlier.

## Data

**Sheet `wards`** — 6 wards in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `ward` | text | Ward |
| B | `admissions` | number (integer) | Admissions per month |
| C | `alos_days` | numeric(8,4) | Average length of stay in days |
| D | `beds` | number (integer) | Beds today |
| E | `alos_target` | numeric(8,4) | Length of stay that the doctors consider possible and safe |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `days` | number (integer) | Days in the month |
| B | `target_occupancy` | numeric(8,4) | Highest occupancy we plan with |

## Answer sheet

Fill the highlighted cells **A2:F7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `wards`; `ward` is a reference to `wards!A2`, `wards!A3`…

## Requirements

- `beds_needed` = admissions × length of stay / days / target occupancy, rounded **up**.
- Half a patient still needs a whole bed.
- `plan`: gap of 0 or more → `Enough beds`; enough with `alos_target` → `Shorten the stay`; otherwise `Add beds`.

## Output

Answer table (range A1:F7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `ward` | Ward |
| 2 | `occupancy` | patient days ÷ available bed days, 4 decimals |
| 3 | `beds_needed` | beds at the target occupancy, whole number |
| 4 | `gap` | beds today − beds needed |
| 5 | `beds_with_target` | beds needed with the shorter stay |
| 6 | `plan` | `Enough beds`, `Shorten the stay` or `Add beds` |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| ward | occupancy | beds_needed | gap | beds_with_target | plan |
|---|---|---|---|---|---|
| ICU | 0.9891 | 13 | -2 | 13 | Add beds |
| Internal | 0.8882 | 36 | -2 | 31 | Shorten the stay |
| Maternity | 0.5673 | 14 | 6 | 13 | Enough beds |
| Orthopedics | 0.8021 | 26 | 1 | 22 | Enough beds |
| Pediatrics | 0.651 | 16 | 4 | 14 | Enough beds |
| Surgery | 0.9496 | 36 | -4 | 32 | Shorten the stay |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUNDUP`, `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
