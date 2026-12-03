# Sort by City, then by Amount

> Topic: **Dynamic Arrays** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TicketBox**, a (fictional) event-ticket platform. Here every answer is **one formula** that spills: type it in A2 and Excel fills the cells below by itself. The number of result rows changes with the data. The operations sheet lists orders city by city (A→Z), biggest first inside each city. Only the ID and the event are shown.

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

- First key: `city`, A→Z. The city is **not** shown, so use `SORTBY` (sort by a column outside the result).
- Second key: `amount`, **descending**, inside each city.
- Every key range covers the same rows as the data: `2:21`.

## Output

Answer table (range A1:B21), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | Order ID |
| 2 | `event` | Event name |

**Row order:** The rows are the spilled result, top to bottom; empty rows below it are ignored.

## Example output on the sample data (20/20 rows)

| order_id | event |
|---|---|
| 40465 | Jazz Night |
| 40474 | Comedy Show |
| 40479 | Film Premiere |
| 40472 | Comedy Show |
| 40471 | Kpop Live |
| 40462 | Kpop Live |
| 40477 | Comedy Show |
| 40480 | Film Premiere |
| 40476 | Kpop Live |
| 40464 | Film Premiere |
| 40469 | Film Premiere |
| 40473 | Comedy Show |
| 40467 | Food Expo |
| 40463 | Jazz Night |
| 40468 | Comedy Show |
| 40470 | Kpop Live |
| 40466 | Film Premiere |
| 40478 | Film Premiere |
| 40475 | Jazz Night |
| 40461 | Comedy Show |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SORTBY` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
