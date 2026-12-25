# Pareto of Return Reasons

> Course: **E-commerce & Retail Analytics** · Topic: **Returns & Seller Quality** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. The operations team can fix two causes of returns this quarter. A Pareto table shows which ones cost the most money.

## Data

**`returns`**

| Column | Type | Description |
|---|---|---|
| `return_id` | INTEGER | return |
| `reason` | TEXT | reason chosen by the customer, can be NULL |
| `refund_amount` | INTEGER | refund (VND) |

## Requirements

- Show a missing reason as `Unknown`; do not drop it.
- `share_pct` = share of the total refunded **amount**, 2 decimals.
- `cumulative_pct` = running share from the largest amount to the smallest, 2 decimals. The last row is 100.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `reason` | reason |
| 2 | `returns` | number of returns |
| 3 | `refunded` | amount refunded |
| 4 | `share_pct` | % of the amount |
| 5 | `cumulative_pct` | running % |

**Sorting:** By `refunded` descending, then `reason` A→Z.

## Example output on the sample data (6/6 rows)

| reason | returns | refunded | share_pct | cumulative_pct |
|---|---|---|---|---|
| Wrong size | 19 | 9030000 | 43.62 | 43.62 |
| Damaged | 7 | 3530000 | 17.05 | 60.68 |
| Not as described | 7 | 3530000 | 17.05 | 77.73 |
| Changed mind | 5 | 3270000 | 15.8 | 93.53 |
| Unknown | 3 | 980000 | 4.73 | 98.26 |
| Late | 2 | 360000 | 1.74 | 100 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
