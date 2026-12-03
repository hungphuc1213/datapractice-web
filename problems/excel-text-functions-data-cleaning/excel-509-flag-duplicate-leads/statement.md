# Flag Duplicate Leads

> Topic: **Text Functions & Data Cleaning** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **LeadFlow**, a (fictional) B2B software company. Sales reps type leads into the CRM by hand, so the export is messy. Before any report, the data must be cleaned with formulas (the raw sheet stays untouched). Some leads were entered twice. The first entry stays, later copies must be flagged.

## Data

**Sheet `leads`** — 15 leads in rows 2-16 on every test

| Column | Name | Type | Description |
|---|---|---|---|
| A | `lead_id` | number (integer) | Lead ID |
| B | `full_name` | text | First and last name as typed (case and spaces are messy) |
| C | `email` | text | Email as typed (may contain capitals and spaces) |
| D | `phone` | text | Phone in any format: spaces, dashes, dots, +84 |
| E | `company_code` | text | COUNTRY-CITY-BRANCH, e.g. VN-HCM-0042 (city codes have 2 or 3 letters) |
| F | `amount_text` | text | Deal size stored as text, e.g. "1,250.50 USD" (blank = unknown) |
| G | `tag1` | text | First tag (may be blank) |
| H | `tag2` | text | Second tag (may be blank) |
| I | `tag3` | text | Third tag (may be blank) |
| J | `ref` | text | Tracking string key=value|key=value… (keys in any order) |
| K | `notes` | text | Free text written by sales |

## Answer sheet

Fill the highlighted cells **A2:C16** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per lead, in the order of the `leads` sheet (Answer row 2 = `leads` row 2); `lead_id` is a reference to `leads!A2`, `leads!A3`…

## Requirements

- `occurrence` counts the email from row 2 **down to the current row only** (expanding range), so the first entry gets 1.
- The start of the range is fixed, the end moves: `leads!$C$2:C2`.
- `status` = "Duplicate" when `occurrence` is **greater than 1**, else "Unique".

## Output

Answer table (range A1:C16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `lead_id` | `lead_id` of the same row of `leads` |
| 2 | `occurrence` | How many times the email has appeared so far (this row included) |
| 3 | `status` | "Duplicate" from the 2nd occurrence, else "Unique" |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| lead_id | occurrence | status |
|---|---|---|
| 4549 | 1 | Unique |
| 4556 | 1 | Unique |
| 4563 | 1 | Unique |
| 4570 | 1 | Unique |
| 4577 | 1 | Unique |
| 4584 | 2 | Duplicate |
| 4591 | 1 | Unique |
| 4598 | 1 | Unique |
| 4605 | 1 | Unique |
| 4612 | 1 | Unique |
| 4619 | 3 | Duplicate |
| 4626 | 1 | Unique |
| 4633 | 1 | Unique |
| 4640 | 4 | Duplicate |
| 4647 | 2 | Duplicate |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `COUNTIF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
