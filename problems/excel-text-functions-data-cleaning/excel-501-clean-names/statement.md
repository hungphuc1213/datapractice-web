# Clean Names

> Topic: **Text Functions & Data Cleaning** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **LeadFlow**, a (fictional) B2B software company. Sales reps type leads into the CRM by hand, so the export is messy. Before any report, the data must be cleaned with formulas (the raw sheet stays untouched). First job: names for the mailing tool.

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

- `clean_name`: remove extra spaces with `TRIM` (also the double spaces **inside** the name).
- Then `PROPER`: capital first letter, rest lower case (An Nguyen, not AN NGUYEN).
- `first_name` = text before the first space **of `clean_name`** (column B): `LEFT(B2, FIND(" ", B2) - 1)`.

## Output

Answer table (range A1:C16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `lead_id` | `lead_id` of the same row of `leads` |
| 2 | `clean_name` | Name with single spaces and Capitalised Words |
| 3 | `first_name` | First word of clean_name |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| lead_id | clean_name | first_name |
|---|---|---|
| 8061 | Minh Nguyen | Minh |
| 8068 | Binh Ngo | Binh |
| 8075 | Khanh Nguyen | Khanh |
| 8082 | Khanh Ngo | Khanh |
| 8089 | Thao Dang | Thao |
| 8096 | Phuong Vo | Phuong |
| 8103 | Giang Hoang | Giang |
| 8110 | Quan Tran | Quan |
| 8117 | Hai Bui | Hai |
| 8124 | Nam Pham | Nam |
| 8131 | Quan Dang | Quan |
| 8138 | Dung Ngo | Dung |
| 8145 | Binh Tran | Binh |
| 8152 | Khanh Hoang | Khanh |
| 8159 | Giang Dang | Giang |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `TRIM`, `PROPER`, `FIND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
