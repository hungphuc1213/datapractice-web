# Sort Orders by Amount

> Topic: **Dynamic Arrays** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TicketBox**, a (fictional) event-ticket platform. Here every answer is **one formula** that spills: type it in A2 and Excel fills the cells below by itself. The number of result rows changes with the data. Finance reviews orders from the biggest to the smallest.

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

- Sort by `amount`, the **5th** column of the range `A:E`.
- Biggest first: sort order **-1** (descending).
- Keep all 5 columns, starting with `order_id` (`sales!A2:E21`).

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

## Example output on the sample data (20/20 rows)

| order_id | event | city | tickets | amount |
|---|---|---|---|---|
| 42521 | Food Expo | Da Nang | 8 | 646.32 |
| 42524 | Ballet Gala | HCMC | 6 | 534.54 |
| 42522 | Jazz Night | Hanoi | 6 | 447.54 |
| 42538 | Jazz Night | HCMC | 8 | 438.16 |
| 42523 | Jazz Night | Da Nang | 5 | 362.65 |
| 42536 | Food Expo | HCMC | 8 | 303.12 |
| 42530 | Food Expo | Hanoi | 3 | 251.97 |
| 42532 | Ballet Gala | Da Nang | 3 | 232.89 |
| 42529 | Kpop Live | Da Nang | 8 | 213.36 |
| 42537 | Jazz Night | Da Nang | 3 | 212.19 |
| 42525 | Ballet Gala | Hanoi | 3 | 209.04 |
| 42528 | Ballet Gala | Da Nang | 2 | 137.12 |
| 42540 | Ballet Gala | HCMC | 8 | 125.52 |
| 42534 | Ballet Gala | HCMC | 2 | 108.62 |
| 42527 | Food Expo | Hanoi | 2 | 101.34 |
| 42533 | Kpop Live | HCMC | 6 | 100.44 |
| 42531 | Jazz Night | HCMC | 2 | 93.4 |
| 42539 | Ballet Gala | Hanoi | 1 | 85.35 |
| 42535 | Jazz Night | Hanoi | 2 | 52.92 |
| 42526 | Kpop Live | Da Nang | 1 | 21.76 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SORT` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
