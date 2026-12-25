# Price or Usage? Split the Cost Difference

> Course: **Manufacturing & Quality Analytics** · Topic: **Cost, BOM & Yield** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. Material cost more than planned. Purchasing and production blame each other. Split the difference for each material.

## Data

**`standards`**

| Column | Type | Description |
|---|---|---|
| `material` | TEXT | material |
| `kg_per_unit` | NUMERIC(10,2) | standard kg per bicycle |
| `std_price` | INTEGER | standard price per kg (VND) |

**`purchases`**

| Column | Type | Description |
|---|---|---|
| `purchase_id` | INTEGER | purchase |
| `material` | TEXT | material |
| `kg` | INTEGER | kg bought and used |
| `price_per_kg` | INTEGER | price paid per kg (VND) |

**`production`**

| Column | Type | Description |
|---|---|---|
| `week` | TEXT | week |
| `units` | INTEGER | bicycles made |

## Requirements

- `standard_cost` = bicycles really made × standard kg × standard price.
- `price_variance` = actual cost − actual kg × standard price.
- `usage_variance` = (actual kg − standard kg for the bicycles made) × standard price. Everything with 0 decimals; positive = more expensive than planned.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `material` | material |
| 2 | `actual_cost` | cost paid |
| 3 | `standard_cost` | cost at standard |
| 4 | `price_variance` | effect of the price |
| 5 | `usage_variance` | effect of the quantity |

**Sorting:** By `material` A→Z.

## Example output on the sample data (4/4 rows)

| material | actual_cost | standard_cost | price_variance | usage_variance |
|---|---|---|---|---|
| Aluminium | 188640000 | 189000000 | -5760000 | 5400000 |
| Paint | 13694000 | 14000000 | 334000 | -640000 |
| Rubber | 27088000 | 25200000 | -2000 | 1890000 |
| Steel tube | 43393000 | 47250000 | -1670000 | -2187000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
