# On Time, In Full

> Course: **Supply Chain & Logistics Analytics** · Topic: **From Order to Delivery** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. Retail customers measure Vela Express with OTIF: an order counts only when **every** line arrives complete by the promised date. One late box fails the whole order.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `region` | TEXT | delivery region |
| `promised_date` | DATE | promised date |

**`order_lines`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `line_no` | INTEGER | line of the order |
| `qty_ordered` | INTEGER | units ordered |

**`shipments`**

| Column | Type | Description |
|---|---|---|
| `shipment_id` | INTEGER | shipment |
| `order_id` | INTEGER | order |
| `line_no` | INTEGER | line delivered; can be split over several shipments |
| `delivered_date` | DATE | delivery day |
| `qty_delivered` | INTEGER | units delivered |

## Requirements

- A line is good when the units delivered **on or before** `promised_date`, all shipments added, reach `qty_ordered`.
- An order is OTIF only when **all** its lines are good. A line without any shipment fails.
- `otif_pct` = OTIF orders / all orders × 100, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `region` | region |
| 2 | `orders` | all orders |
| 3 | `otif_orders` | OTIF orders |
| 4 | `otif_pct` | OTIF rate |

**Sorting:** By `otif_pct` ascending (worst first), then `region` A→Z.

## Example output on the sample data (3/3 rows)

| region | orders | otif_orders | otif_pct |
|---|---|---|---|
| Central | 10 | 4 | 40 |
| North | 13 | 7 | 53.85 |
| South | 11 | 6 | 54.55 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
