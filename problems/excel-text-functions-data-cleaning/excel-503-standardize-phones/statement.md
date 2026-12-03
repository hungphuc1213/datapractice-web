# Standardize Phone Numbers

> Topic: **Text Functions & Data Cleaning** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **LeadFlow**, a (fictional) B2B software company. Sales reps type leads into the CRM by hand, so the export is messy. Before any report, the data must be cleaned with formulas (the raw sheet stays untouched). The call-centre dialler needs one format: only digits, local numbers starting with 0.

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

- `digits`: remove the **spaces**.
- Also remove the **dashes** and the **dots** (three nested `SUBSTITUTE`).
- `phone_local`: when `digits` starts with "+84", replace those 3 characters by "0".

## Output

Answer table (range A1:C16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `lead_id` | `lead_id` of the same row of `leads` |
| 2 | `digits` | Phone without spaces, dashes and dots |
| 3 | `phone_local` | digits with +84 replaced by 0 |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| lead_id | digits | phone_local |
|---|---|---|
| 6795 | 0925427592 | 0925427592 |
| 6802 | 0936614959 | 0936614959 |
| 6809 | 0902210338 | 0902210338 |
| 6816 | 0943586935 | 0943586935 |
| 6823 | 0947967080 | 0947967080 |
| 6830 | 0960023246 | 0960023246 |
| 6837 | 0932390729 | 0932390729 |
| 6844 | 0902874641 | 0902874641 |
| 6851 | 0940675263 | 0940675263 |
| 6858 | 0945972757 | 0945972757 |
| 6865 | 0979119227 | 0979119227 |
| 6872 | 0968539087 | 0968539087 |
| 6879 | 0928990123 | 0928990123 |
| 6886 | 0922610286 | 0922610286 |
| 6893 | 0955906026 | 0955906026 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SUBSTITUTE` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
