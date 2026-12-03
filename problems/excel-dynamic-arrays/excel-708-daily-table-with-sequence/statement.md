# Daily Revenue Table with SEQUENCE

> Topic: **Dynamic Arrays** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TicketBox**, a (fictional) event-ticket platform. Here every answer is **one formula** that spills: type it in A2 and Excel fills the cells below by itself. The number of result rows changes with the data. The daily chart needs one row per calendar day, including days without orders.

## Data

**Sheet `sales`** — 20 orders in rows 2-21 on every test

| Column | Name | Type | Description |
|---|---|---|---|
| A | `order_id` | number (integer) | Order ID |
| B | `event` | text | Event name |
| C | `city` | text | City of the event |
| D | `tickets` | number (integer) | Tickets in the order |
| E | `amount` | number (2 decimals) | Amount paid (USD) |
| F | `order_date` | date | Order date |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `city` | text | City to analyse |
| B | `min_tickets` | number (integer) | Smallest order size of interest |
| C | `top_n` | number (integer) | How many orders to show in the top list |
| D | `start_date` | date | First day of the daily table |
| E | `days` | number (integer) | Number of days in the daily table |

## Answer sheet

Fill the highlighted cells **A2:B12** of the `Answer` sheet with formulas. Row 1 already holds the labels. Write **one** formula in A2; it spills down (and right). Leave the other cells empty: a value in the way gives #SPILL!.

## Requirements

- Column A starts at `settings!$D$2` (a date) and goes up by 1 day: `SEQUENCE(rows, 1, start, 1)`.
- The number of rows is `settings!$E$2`.
- Column B = revenue: `SUMIFS` of `amount` for each day of the list (one formula: `LET` + `HSTACK`).

## Output

Answer table (range A1:B12), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `day` | Each day from start_date, `days` days |
| 2 | `revenue` | Amount of the orders of that day (0 if none) |

**Row order:** One row per day, from start_date; empty rows below are ignored.

## Example output on the sample data (7/7 rows)

| day | revenue |
|---|---|
| 2026-10-03 | 533.42 |
| 2026-10-04 | 2517.82 |
| 2026-10-05 | 694.21 |
| 2026-10-06 | 829.37 |
| 2026-10-07 | 856.61 |
| 2026-10-08 | 0 |
| 2026-10-09 | 737.18 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SEQUENCE`, `SUMIFS`, `HSTACK` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
