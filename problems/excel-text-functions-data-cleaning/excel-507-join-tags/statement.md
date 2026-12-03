# Join Tags into One Cell

> Topic: **Text Functions & Data Cleaning** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **LeadFlow**, a (fictional) B2B software company. Sales reps type leads into the CRM by hand, so the export is messy. Before any report, the data must be cleaned with formulas (the raw sheet stays untouched). The newsletter tool imports tags as one comma-separated field.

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

Fill the highlighted cells **A2:B16** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per lead, in the order of the `leads` sheet (Answer row 2 = `leads` row 2); `lead_id` is a reference to `leads!A2`, `leads!A3`…

## Requirements

- Join `tag1`, `tag2`, `tag3` with the delimiter **", "** (comma + space).
- Skip blank tags: no `, ,` and no comma at the end (`TEXTJOIN(…, TRUE, …)`).
- A lead with no tag at all shows `"No tags"`.

## Output

Answer table (range A1:B16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `lead_id` | `lead_id` of the same row of `leads` |
| 2 | `tags` | tag1, tag2, tag3 joined with ", " (blanks skipped); "No tags" if none |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| lead_id | tags |
|---|---|
| 7724 | vip, trial |
| 7731 | trial, vip, b2b |
| 7738 | vip, webinar |
| 7745 | newsletter, vip |
| 7752 | trial, webinar, b2b |
| 7759 | newsletter, vip |
| 7766 | newsletter, b2b, webinar |
| 7773 | trial, vip, newsletter |
| 7780 | b2b, trial, webinar |
| 7787 | newsletter, trial |
| 7794 | trial, b2b |
| 7801 | vip, b2b |
| 7808 | webinar, b2b, newsletter |
| 7815 | newsletter, vip, webinar |
| 7822 | webinar, b2b, trial |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `TEXTJOIN` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
