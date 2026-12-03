# Left Lookup with INDEX / MATCH

> Topic: **Lookup & Reference** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **DeskHub**, a (fictional) online store selling office gear. Orders only store codes; names, prices and rates live on other sheets, so most reports start with a lookup. Support agents type the customer's name; the CRM needs the customer ID, which sits to the **left** of the name.

## Data

**Sheet `tickets`** — 10 tickets in rows 2-11

| Column | Name | Type | Description |
|---|---|---|---|
| A | `ticket_id` | number (integer) | Support ticket ID |
| B | `customer_name` | text | Name typed by the support agent (matches `customers`) |
| C | `issue` | text | Issue type |

**Sheet `customers`** — 12 customers in rows 2-13

| Column | Name | Type | Description |
|---|---|---|---|
| A | `customer_id` | number (integer) | Customer ID (the list is **not** sorted) |
| B | `customer_name` | text | Full name |
| C | `city` | text | City |
| D | `segment` | text | Consumer, Business or Education |

## Answer sheet

Fill the highlighted cells **A2:B11** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per ticket, in the order of the `tickets` sheet; `ticket_id` is a reference to `tickets!A2`, `tickets!A3`…

## Requirements

- MATCH finds the row of the name (exact match, `0`); **INDEX returns the ID column** `customers!A`, to the left of the names.
- The MATCH range and the INDEX range start on the **same row** (both `2:13`), so position n points to the same customer.
- Both ranges are **absolute**.

## Output

Answer table (range A1:B11), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `ticket_id` | `ticket_id` of the same row of `tickets` |
| 2 | `customer_id` | ID of the customer named on the ticket |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (10/10 rows)

| ticket_id | customer_id |
|---|---|
| 900 | 152 |
| 901 | 288 |
| 902 | 272 |
| 903 | 152 |
| 904 | 374 |
| 905 | 286 |
| 906 | 286 |
| 907 | 374 |
| 908 | 374 |
| 909 | 392 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `INDEX`, `MATCH` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
