# Event Totals in One Formula

> Topic: **Dynamic Arrays** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TicketBox**, a (fictional) event-ticket platform. Here every answer is **one formula** that spills: type it in A2 and Excel fills the cells below by itself. The number of result rows changes with the data. A revenue report with one row per event that grows by itself when a new event appears, written as a single formula in A2.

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

- Column A: every event once, A→Z (`SORT(UNIQUE(…))`).
- Name that list with `LET` and compute the totals **on the same list**: `SUMIFS(…, e)` returns one total per item of `e`, in the same order.
- The total is the sum of `amount`; `HSTACK(e, totals)` puts the two columns side by side.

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
| Ballet Gala | 985.84 |
| Comedy Show | 1577.04 |
| Food Expo | 942.99 |
| Kpop Live | 1063.16 |
| Rock Fest | 944.37 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `UNIQUE`, `SUMIFS`, `LET`, `HSTACK` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
