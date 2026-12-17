# Boxes and Billable Weight

> Course: **SQL Fundamentals** · Topic: **Strings, NULLs & Casting** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at LeadHub, a fictional training center that mails printed course kits to its learners. Each shipment is a row of `shipments`.

## Data

**`shipments`**

| Column | Type | Description |
|---|---|---|
| `shipment_id` | INTEGER | shipment id |
| `course_kits` | INTEGER | number of course kits to send (can be 0) |
| `kits_per_box` | INTEGER | kits that fit in one box |
| `weight_kg` | NUMERIC(6,2) | total weight in kg |

## Requirements

- `boxes`: number of boxes needed = course_kits / kits_per_box **rounded up** (13 kits, 6 per box → 3 boxes; 12 → 2; 0 → 0), integer.
- `billable_kg`: `weight_kg` rounded **up** to the next half kilogram (2.10 → 2.5; 2.50 → 2.5; 2.51 → 3.0).
- `fill_rate`: course_kits / (boxes × kits_per_box) × 100, rounded to 1 decimal; NULL when boxes = 0.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `shipment_id` | shipment id |
| 2 | `boxes` | boxes, rounded up |
| 3 | `billable_kg` | weight rounded up to 0.5 kg |
| 4 | `fill_rate` | % of box capacity used, 1 decimal |

**Sorting:** By `shipment_id` ascending.

## Example output on the sample data (10/10 rows)

| shipment_id | boxes | billable_kg | fill_rate |
|---|---|---|---|
| 1 | 2 | 7.5 | 100 |
| 2 | 3 | 11 | 100 |
| 3 | 6 | 13 | 94.4 |
| 4 | 7 | 15 | 92.9 |
| 5 | 3 | 7 | 94.4 |
| 6 | 4 | 15 | 100 |
| 7 | 3 | 8 | 73.3 |
| 8 | 2 | 8.5 | 95.8 |
| 9 | 2 | 5.5 | 70 |
| 10 | 0 | 0.5 | NULL |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
