# Kit Popularity Percentiles

> Course: **Intermediate SQL** · Topic: **Advanced Window Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at FreshBox, a fictional meal-kit delivery company with kitchens in several cities. Menu managers compare each kit with the other kits of the same cuisine.

## Data

**`kits`**

| Column | Type | Description |
|---|---|---|
| `kit_id` | INTEGER | meal kit id |
| `cuisine` | TEXT | cuisine |
| `orders` | INTEGER | orders last month |

## Requirements

- Within each cuisine, ordered by `orders` ascending:
- `pct_rank` = `PERCENT_RANK()` (0 for the lowest, 1 for the highest; ties share a value), rounded to 3 decimals;
- `cume_dist` = `CUME_DIST()` (share of kits with orders ≤ this kit's), rounded to 3 decimals;
- `top_quartile`: `'yes'` when cume_dist > 0.75, otherwise `'no'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `kit_id` | kit id |
| 2 | `cuisine` | cuisine |
| 3 | `orders` | orders |
| 4 | `pct_rank` | PERCENT_RANK, 3 decimals |
| 5 | `cume_dist` | CUME_DIST, 3 decimals |
| 6 | `top_quartile` | 'yes' / 'no' |

**Sorting:** By `cuisine`, `orders`, then `kit_id` ascending.

## Example output on the sample data (12/12 rows)

| kit_id | cuisine | orders | pct_rank | cume_dist | top_quartile |
|---|---|---|---|---|---|
| 8 | Italian | 55 | 0 | 0.333 | no |
| 11 | Italian | 120 | 0.5 | 0.667 | no |
| 10 | Italian | 200 | 1 | 1 | yes |
| 9 | Korean | 40 | 0 | 0.2 | no |
| 3 | Korean | 55 | 0.25 | 0.6 | no |
| 5 | Korean | 55 | 0.25 | 0.6 | no |
| 1 | Korean | 150 | 0.75 | 1 | yes |
| 2 | Korean | 150 | 0.75 | 1 | yes |
| 7 | Vietnamese | 55 | 0 | 0.25 | no |
| 4 | Vietnamese | 90 | 0.333 | 0.75 | no |
| 6 | Vietnamese | 90 | 0.333 | 0.75 | no |
| 12 | Vietnamese | 150 | 1 | 1 | yes |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
