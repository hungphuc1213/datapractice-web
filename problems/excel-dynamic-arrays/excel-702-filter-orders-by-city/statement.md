# Filter Orders by City

> Topic: **Dynamic Arrays** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TicketBox**, a (fictional) event-ticket platform. Here every answer is **one formula** that spills: type it in A2 and Excel fills the cells below by itself. The number of result rows changes with the data. The city manager of `settings!A2` wants the list of their orders.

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

- Keep the rows of `sales!A2:E21` whose `city` (`sales!C2:C21`, **same rows**) equals the city.
- The city comes from `settings!$A$2`.
- If no order matches, show `"None"` (3rd argument of FILTER).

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

## Example output on the sample data (11/11 rows)

| order_id | event | city | tickets | amount |
|---|---|---|---|---|
| 41158 | Jazz Night | Hanoi | 5 | 158.9 |
| 41159 | Film Premiere | Hanoi | 6 | 122.46 |
| 41160 | Jazz Night | Hanoi | 3 | 155.52 |
| 41162 | Jazz Night | Hanoi | 2 | 167.32 |
| 41163 | Kpop Live | Hanoi | 6 | 357.3 |
| 41164 | Jazz Night | Hanoi | 8 | 384.08 |
| 41165 | Jazz Night | Hanoi | 8 | 699.2 |
| 41166 | Jazz Night | Hanoi | 3 | 107.76 |
| 41168 | Rock Fest | Hanoi | 2 | 179.02 |
| 41173 | Ballet Gala | Hanoi | 7 | 323.89 |
| 41176 | Jazz Night | Hanoi | 6 | 359.58 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `FILTER` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
