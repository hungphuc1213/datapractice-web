# Top N Orders

> Topic: **Dynamic Arrays** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TicketBox**, a (fictional) event-ticket platform. Here every answer is **one formula** that spills: type it in A2 and Excel fills the cells below by itself. The number of result rows changes with the data. The weekly e-mail shows the `settings!C2` biggest orders.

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

Fill the highlighted cells **A2:E21** of the `Answer` sheet with formulas. Row 1 already holds the labels. Write **one** formula in A2; it spills down (and right). Leave the other cells empty: a value in the way gives #SPILL!.

## Requirements

- Sort by `amount` **descending** first.
- Keep the number of rows given in `settings!$C$2` (`TAKE`).
- Sort **then** take: `TAKE(SORT(…), n)`.

## Output

Answer table (range A1:E21), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | Order ID |
| 2 | `event` | Event name |
| 3 | `city` | City |
| 4 | `tickets` | Tickets |
| 5 | `amount` | Amount (USD) |

**Row order:** The rows are the spilled result, top to bottom; empty rows below it are ignored.

## Example output on the sample data (3/3 rows)

| order_id | event | city | tickets | amount |
|---|---|---|---|---|
| 40082 | Film Premiere | Hanoi | 8 | 628.8 |
| 40077 | Film Premiere | Hanoi | 6 | 326.88 |
| 40073 | Kpop Live | HCMC | 3 | 248.22 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `TAKE`, `SORT` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
