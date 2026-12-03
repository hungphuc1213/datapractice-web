# Average Ticket Price with LET

> Topic: **Dynamic Arrays** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TicketBox**, a (fictional) event-ticket platform. Here every answer is **one formula** that spills: type it in A2 and Excel fills the cells below by itself. The number of result rows changes with the data. What did one ticket cost on average in the city of `settings!A2`?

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

Fill the highlighted cells **A2:B2** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- Average ticket price = **total amount ÷ total tickets** (weighted), not the average of each order's price.
- Only the orders of the city of `settings!$A$2` (`FILTER`).
- Round to **2 decimals**. Use `LET` to compute the city test once and reuse it.

## Output

Answer table (range A1:B2), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | The city of settings!A2 |
| 2 | `avg_ticket_price` | Total amount ÷ total tickets of the city, 2 decimals |

**Row order:** One row (row 2).

## Example output on the sample data (1/1 rows)

| city | avg_ticket_price |
|---|---|
| Hanoi | 50.12 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `LET`, `FILTER` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
