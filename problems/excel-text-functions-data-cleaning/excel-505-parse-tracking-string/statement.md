# Parse the Tracking String

> Topic: **Text Functions & Data Cleaning** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **LeadFlow**, a (fictional) B2B software company. Sales reps type leads into the CRM by hand, so the export is messy. Before any report, the data must be cleaned with formulas (the raw sheet stays untouched). Each lead carries a tracking string such as `campaign=launch|source=google|medium=cpc`. Marketing wants the source and the campaign.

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

- `source` = the text after **"source="** (the keys are in any order).
- It stops at the next "|"; when the key is the last one there is none, so append "|" first: `TEXTBEFORE(TEXTAFTER(…)&"|","|")`.
- `campaign`: same pattern with "campaign=" (cut at the next "|").

## Output

Answer table (range A1:C16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `lead_id` | `lead_id` of the same row of `leads` |
| 2 | `source` | Value of the source key |
| 3 | `campaign` | Value of the campaign key |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| lead_id | source | campaign |
|---|---|---|
| 5284 | google | retarget |
| 5291 | tiktok | summer26 |
| 5298 | google | retarget |
| 5305 | linkedin | summer26 |
| 5312 | email | retarget |
| 5319 | facebook | summer26 |
| 5326 | google | blackfriday |
| 5333 | facebook | blackfriday |
| 5340 | tiktok | summer26 |
| 5347 | facebook | blackfriday |
| 5354 | tiktok | launch |
| 5361 | facebook | blackfriday |
| 5368 | linkedin | webinar9 |
| 5375 | google | summer26 |
| 5382 | linkedin | blackfriday |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `TEXTAFTER`, `TEXTBEFORE` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
