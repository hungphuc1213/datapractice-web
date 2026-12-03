# Find the Divergence and the Hidden Gem

> Course: **Data Storytelling** · Topic: **Narrative Flow & Techniques** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Lotus Mart, a fictional convenience-store chain in 8 cities. You are preparing a monthly business review and need the two things that make a story interesting: a divergence and a hidden gem.

## Data

**`city_monthly`**

| Column | Type | Description |
|---|---|---|
| `month` | DATE | first day of the month (two months) |
| `city` | TEXT | city |
| `revenue` | BIGINT | revenue (VND) |
| `new_customers` | INTEGER | first-time loyalty members |

## Requirements

- Compare the later month with the earlier month per city: `revenue_growth` and `customer_growth` in % (2 decimals).
- `revenue_share` = city revenue in the later month / total revenue of the later month × 100 (2 decimals).
- `label` = 'divergence' when the two growths have opposite signs (one > 0, the other < 0);
- otherwise 'hidden gem' when revenue_share < 10 and revenue_growth > 2 × the chain's total revenue growth; otherwise 'normal'.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | city |
| 2 | `revenue_share` | % of the later month's revenue |
| 3 | `revenue_growth` | % revenue growth |
| 4 | `customer_growth` | % new-customer growth |
| 5 | `label` | 'divergence', 'hidden gem' or 'normal' |

**Sorting:** By `label` A→Z, then `revenue_share` descending.

## Example output on the sample data (8/8 rows)

| city | revenue_share | revenue_growth | customer_growth | label |
|---|---|---|---|---|
| Hue | 3.43 | 2.63 | -2.64 | divergence |
| Da Nang | 2.76 | 8.35 | -12.33 | divergence |
| Vung Tau | 6.4 | 42.75 | 35.84 | hidden gem |
| Nha Trang | 4.22 | 9.09 | 5.56 | hidden gem |
| Ha Noi | 38.13 | 5.08 | 5.88 | normal |
| Ho Chi Minh | 31.54 | -4.52 | -2.53 | normal |
| Can Tho | 7.2 | 6.49 | 6.86 | normal |
| Hai Phong | 6.33 | -1.37 | -3.04 | normal |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
