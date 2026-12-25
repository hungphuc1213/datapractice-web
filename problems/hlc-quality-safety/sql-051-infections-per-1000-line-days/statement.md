# Infections per 1,000 Line Days

> Course: **Healthcare Analytics** · Topic: **Quality and Patient Safety** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. The ICU has the most catheter infections, and also the most patients with a catheter. A fair comparison divides by the days at risk.

## Data

**`line_days`**

| Column | Type | Description |
|---|---|---|
| `month` | DATE | month |
| `ward` | TEXT | ward |
| `line_days` | INTEGER | days on which a patient had a catheter, added over all patients |

**`infections`**

| Column | Type | Description |
|---|---|---|
| `case_id` | INTEGER | case |
| `ward` | TEXT | ward |
| `detected_on` | DATE | day of detection |
| `status` | TEXT | 'confirmed' or 'suspected' |

## Requirements

- Use the whole second quarter (three months). Count `confirmed` infections only.
- `rate_per_1000` = infections / line days × 1,000, 2 decimals. A ward without infections has 0.
- `note`: fewer than 500 line days → `Too few line days`; rate (unrounded) above 2 → `Above target`; otherwise `On target`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `ward` | ward |
| 2 | `line_days` | days at risk |
| 3 | `infections` | confirmed infections |
| 4 | `rate_per_1000` | infections per 1,000 line days |
| 5 | `note` | reading aid |

**Sorting:** By `ward` A→Z.

## Example output on the sample data (5/5 rows)

| ward | line_days | infections | rate_per_1000 | note |
|---|---|---|---|---|
| ICU | 1701 | 7 | 4.12 | Above target |
| Internal | 1176 | 2 | 1.7 | On target |
| Maternity | 127 | 0 | 0 | Too few line days |
| Surgery | 1174 | 3 | 2.56 | Above target |
| Urology | 213 | 1 | 4.69 | Too few line days |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
