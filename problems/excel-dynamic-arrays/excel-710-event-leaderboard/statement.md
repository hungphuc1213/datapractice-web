# Event Leaderboard (Case Study)

> Topic: **Dynamic Arrays** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TicketBox**, a (fictional) event-ticket platform. Here every answer is **one formula** that spills: type it in A2 and Excel fills the cells below by itself. The number of result rows changes with the data. The homepage shows a leaderboard: events by total revenue, best first.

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

Fill the highlighted cells **A2:B21** of the `Answer` sheet with formulas. Row 1 already holds the labels. Write **one** formula in A2; it spills down (and right). Leave the other cells empty: a value in the way gives #SPILL!.

## Requirements

- One row per event: sort the **UNIQUE** list, not the raw column.
- Order by total revenue, highest first (`SORTBY(…, totals, -1)`), not alphabetically.
- Sort the two columns **together**: `SORTBY(HSTACK(e, t), t, -1)`, so each total stays next to its event.

## Output

Answer table (range A1:B21), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `event` | Event name |
| 2 | `revenue` | Total amount of the event |

**Row order:** The rows are the spilled result, top to bottom; empty rows below it are ignored.

## Example output on the sample data (5/5 rows)

| event | revenue |
|---|---|
| Kpop Live | 2391.73 |
| Film Premiere | 1279.37 |
| Comedy Show | 1127.74 |
| Rock Fest | 1000.89 |
| Jazz Night | 784.62 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SORTBY`, `UNIQUE`, `SUMIFS`, `LET`, `HSTACK` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
