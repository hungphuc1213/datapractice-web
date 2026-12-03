# Split the Company Code

> Topic: **Text Functions & Data Cleaning** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **LeadFlow**, a (fictional) B2B software company. Sales reps type leads into the CRM by hand, so the export is messy. Before any report, the data must be cleaned with formulas (the raw sheet stays untouched). The company code packs three fields: COUNTRY-CITY-BRANCH. Territory planning needs them in separate columns.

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

Fill the highlighted cells **A2:D16** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per lead, in the order of the `leads` sheet (Answer row 2 = `leads` row 2); `lead_id` is a reference to `leads!A2`, `leads!A3`…

## Requirements

- `country` = text **before** the first "-" (`TEXTBEFORE`), without the dash.
- `city` = text **between** the dashes: its length varies (HN, HCM), so do not count characters.
- `branch_no` = last part converted to a **number** with `VALUE` (0042 -> 42).

## Output

Answer table (range A1:D16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `lead_id` | `lead_id` of the same row of `leads` |
| 2 | `country` | Text before the first dash |
| 3 | `city` | Text between the two dashes |
| 4 | `branch_no` | Last part as a number (0042 -> 42) |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| lead_id | country | city | branch_no |
|---|---|---|---|
| 4661 | VN | DN | 820 |
| 4668 | VN | HN | 208 |
| 4675 | VN | HCM | 452 |
| 4682 | TH | BKK | 521 |
| 4689 | SG | SGN | 925 |
| 4696 | VN | DN | 719 |
| 4703 | TH | BKK | 53 |
| 4710 | VN | HN | 313 |
| 4717 | SG | SGN | 14 |
| 4724 | VN | HN | 718 |
| 4731 | SG | SGN | 102 |
| 4738 | VN | HN | 237 |
| 4745 | SG | SGN | 727 |
| 4752 | VN | HCM | 121 |
| 4759 | VN | HN | 831 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `TEXTBEFORE`, `TEXTAFTER`, `VALUE` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
