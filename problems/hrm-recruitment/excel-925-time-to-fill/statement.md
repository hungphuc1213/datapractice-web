# Time to Fill, Open Positions Included

> Topic: **Recruitment Analytics** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. Two of eight positions are still open. The old report simply left them out. Yours shows how long the teams have really been waiting.

## Data

**Sheet `positions`** — 8 positions in rows 2-9

| Column | Name | Type | Description |
|---|---|---|---|
| A | `position` | text | Position |
| B | `opened` | date | Position opened |
| C | `hire_applied` | date | Application of the person hired (empty = open) |
| D | `offer_accepted` | date | Offer accepted (empty = open) |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `report_date` | date | Report date |
| B | `target_days` | number (integer) | Target in days |

## Answer sheet

Fill the highlighted cells **A2:E9** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `positions`; `position` is a reference to `positions!A2`, `positions!A3`…

## Requirements

- `days_open` = `offer_accepted` − `opened`. For an open position count until `report_date`.
- `time_to_hire` = `offer_accepted` − `hire_applied`. Empty text (`""`) for open positions.
- `over_target` = `yes` when `days_open` is above `target_days`, for filled **and** open positions.

## Output

Answer table (range A1:E9), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `position` | Position |
| 2 | `status` | Open or Filled |
| 3 | `days_open` | days without a person |
| 4 | `time_to_hire` | days from application to acceptance, empty text when open |
| 5 | `over_target` | yes or no |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (8/8 rows)

| position | status | days_open | time_to_hire | over_target |
|---|---|---|---|---|
| P201 | Filled | 60 | 41 | no |
| P202 | Filled | 55 | 27 | no |
| P203 | Open | 155 |  | yes |
| P204 | Filled | 79 | 39 | yes |
| P205 | Filled | 43 | 39 | no |
| P206 | Filled | 33 | 22 | no |
| P207 | Open | 138 |  | yes |
| P208 | Filled | 74 | 42 | yes |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
