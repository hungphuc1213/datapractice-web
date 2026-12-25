# OEE Calculator for Six Shifts

> Topic: **Production and OEE** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. The supervisors want a sheet in which they enter one shift and see at once which factor to work on.

## Data

**Sheet `shifts`** — 6 shifts in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `shift` | text | Shift |
| B | `shift_min` | number (integer) | Length of the shift (minutes) |
| C | `break_min` | number (integer) | Planned breaks |
| D | `downtime_min` | number (integer) | Breakdowns and changeovers |
| E | `ideal_cycle_min` | number (2 decimals) | Ideal minutes per unit |
| F | `total_units` | number (integer) | Units made |
| G | `scrap_units` | number (integer) | Defective units |

## Answer sheet

Fill the highlighted cells **A2:F7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `shifts`; `shift` is a reference to `shifts!A2`, `shifts!A3`…

## Requirements

- Planned time = `shift_min` − `break_min`. Run time = planned time − `downtime_min`.
- `performance` = `ideal_cycle_min` × `total_units` ÷ run time.
- `oee` = availability × performance × quality. `weakest` = the smallest of the three.

## Output

Answer table (range A1:F7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `shift` | Shift |
| 2 | `availability` | run time ÷ planned time, 4 decimals |
| 3 | `performance` | ideal cycle × units ÷ run time, 4 decimals |
| 4 | `quality` | good ÷ total units, 4 decimals |
| 5 | `oee` | product of the three factors, 3 decimals |
| 6 | `weakest` | Availability, Performance or Quality |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| shift | availability | performance | quality | oee | weakest |
|---|---|---|---|---|---|
| S1 | 0.9733 | 0.8265 | 0.9061 | 0.729 | Performance |
| S2 | 0.8023 | 0.9226 | 0.9938 | 0.736 | Availability |
| S3 | 0.9747 | 0.7453 | 1 | 0.726 | Performance |
| S4 | 0.8178 | 0.837 | 0.9221 | 0.631 | Availability |
| S5 | 0.9608 | 0.698 | 0.9181 | 0.616 | Performance |
| S6 | 0.6593 | 0.6826 | 0.9177 | 0.413 | Availability |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND`, `MIN` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
