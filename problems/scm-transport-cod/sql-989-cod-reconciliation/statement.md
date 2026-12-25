# COD Reconciliation by Carrier

> Course: **Supply Chain & Logistics Analytics** · Topic: **Transport Cost & COD** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. With cash on delivery (COD), the carrier collects cash at the door and transfers it later, sometimes in parts. Finance wants to know which carrier still holds the money.

## Data

**`deliveries`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `carrier` | TEXT | carrier |
| `status` | TEXT | 'delivered' or 'returned' |
| `cod_amount` | INTEGER | cash to collect at the door (VND) |

**`remittances`**

| Column | Type | Description |
|---|---|---|
| `remittance_id` | INTEGER | transfer to Finance |
| `order_id` | INTEGER | order; can be paid in several transfers |
| `amount` | INTEGER | amount transferred (VND) |

## Requirements

- Only `delivered` orders owe money: a returned parcel collects nothing.
- `cod_due` = cash to hand over; `cod_received` = everything transferred for those orders.
- `outstanding` = `cod_due` − `cod_received`; `open_orders` = orders not fully paid, including orders without any transfer.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `carrier` | carrier |
| 2 | `cod_due` | cash due |
| 3 | `cod_received` | cash received |
| 4 | `outstanding` | still missing |
| 5 | `open_orders` | orders not fully paid |

**Sorting:** By `outstanding` descending, then `carrier` A→Z.

## Example output on the sample data (3/3 rows)

| carrier | cod_due | cod_received | outstanding | open_orders |
|---|---|---|---|---|
| RedVan | 5540000 | 3140000 | 2400000 | 4 |
| FastGo | 5700000 | 4080000 | 1620000 | 5 |
| ViaPost | 5770000 | 4910000 | 860000 | 3 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
