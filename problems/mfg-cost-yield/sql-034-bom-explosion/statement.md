# BOM Explosion with a Recursive Query

> Course: **Manufacturing & Quality Analytics** · Topic: **Cost, BOM & Yield** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. Purchasing needs the raw parts for two orders. The bill of materials has several levels, and bolts are used in more than one place.

## Data

**`bom`**

| Column | Type | Description |
|---|---|---|
| `parent` | TEXT | product or assembly |
| `component` | TEXT | part it contains |
| `quantity` | INTEGER | pieces per parent |

**`orders`**

| Column | Type | Description |
|---|---|---|
| `product` | TEXT | bicycle |
| `quantity` | INTEGER | bicycles ordered |

## Requirements

- Follow the BOM to the lowest level and **multiply** the quantities on the way.
- Return only purchased parts: components that are not a parent themselves (no Wheel, Hub, Frame or Box).
- One row per part, with the total over both orders and all places where it is used.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `component` | purchased part |
| 2 | `needed` | pieces needed |

**Sorting:** By `component` A→Z.

## Example output on the sample data (6/6 rows)

| component | needed |
|---|---|
| Bearing | 1740 |
| Bolt | 7970 |
| Panel | 850 |
| Rim | 870 |
| Spoke | 27840 |
| Tube | 2800 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
