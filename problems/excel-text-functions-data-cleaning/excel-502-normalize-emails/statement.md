# Normalize Emails and Domains

> Topic: **Text Functions & Data Cleaning** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **LeadFlow**, a (fictional) B2B software company. Sales reps type leads into the CRM by hand, so the export is messy. Before any report, the data must be cleaned with formulas (the raw sheet stays untouched). The email tool rejects addresses with capitals or spaces, and marketing wants to know which domains leads use.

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

- `email_clean` is in **lower case** (`LOWER`).
- Remove **every** space, also around the @: `SUBSTITUTE(text, " ", "")`.
- `domain` = the part of `email_clean` **after** "@" (`TEXTAFTER`).

## Output

Answer table (range A1:C16), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `lead_id` | `lead_id` of the same row of `leads` |
| 2 | `email_clean` | Email in lower case without any space |
| 3 | `domain` | Part of email_clean after @ |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (15/15 rows)

| lead_id | email_clean | domain |
|---|---|---|
| 5615 | phuong.vo6@lotus.com.vn | lotus.com.vn |
| 5622 | nam.bui18@techcorp.io | techcorp.io |
| 5629 | dung.le51@techcorp.io | techcorp.io |
| 5636 | nam.pham47@lotus.com.vn | lotus.com.vn |
| 5643 | dung.tran97@techcorp.io | techcorp.io |
| 5650 | vy.pham18@techcorp.io | techcorp.io |
| 5657 | nam.hoang33@outlook.com | outlook.com |
| 5664 | giang.vo56@acme.vn | acme.vn |
| 5671 | quan.tran47@outlook.com | outlook.com |
| 5678 | chi.bui19@techcorp.io | techcorp.io |
| 5685 | an.nguyen84@lotus.com.vn | lotus.com.vn |
| 5692 | minh.hoang30@techcorp.io | techcorp.io |
| 5699 | tuan.dang88@acme.vn | acme.vn |
| 5706 | minh.bui13@lotus.com.vn | lotus.com.vn |
| 5713 | lan.ngo11@gmail.com | gmail.com |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `LOWER`, `SUBSTITUTE`, `TEXTAFTER` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
