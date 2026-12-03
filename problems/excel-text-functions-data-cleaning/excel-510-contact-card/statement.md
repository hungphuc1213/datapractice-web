# Build a Clean Contact Line

> Topic: **Text Functions & Data Cleaning** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **LeadFlow**, a (fictional) B2B software company. Sales reps type leads into the CRM by hand, so the export is messy. Before any report, the data must be cleaned with formulas (the raw sheet stays untouched). The email client imports contacts as one line: `An Nguyen <an.nguyen12@acme.vn>`.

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

- The name is `PROPER(TRIM(full_name))`: single spaces inside.
- The email is in lower case without spaces.
- Exact format: name, **one space**, `<`, email, `>` (join with `&`).

## Output

Answer table (range A1:B16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `lead_id` | `lead_id` of the same row of `leads` |
| 2 | `contact` | Clean name, a space, then the clean email between < > |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| lead_id | contact |
|---|---|
| 4218 | Minh Dang <minh.dang63@gmail.com> |
| 4225 | Vy Bui <vy.bui51@techcorp.io> |
| 4232 | An Bui <an.bui13@gmail.com> |
| 4239 | Giang Hoang <giang.hoang84@acme.vn> |
| 4246 | Tuan Do <tuan.do58@acme.vn> |
| 4253 | Giang Le <giang.le31@lotus.com.vn> |
| 4260 | Hai Pham <hai.pham95@outlook.com> |
| 4267 | An Dang <an.dang62@outlook.com> |
| 4274 | Lan Le <lan.le3@outlook.com> |
| 4281 | Giang Bui <giang.bui60@techcorp.io> |
| 4288 | Chi Tran <chi.tran2@techcorp.io> |
| 4295 | Phuong Ngo <phuong.ngo81@techcorp.io> |
| 4302 | Lan Vo <lan.vo94@gmail.com> |
| 4309 | Phuong Dang <phuong.dang78@outlook.com> |
| 4316 | Quan Hoang <quan.hoang1@outlook.com> |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `PROPER`, `TRIM`, `LOWER` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
