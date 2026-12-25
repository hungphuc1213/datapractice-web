# Length of Stay against the Benchmark

> Course: **Healthcare Analytics** · Topic: **Beds and Length of Stay** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. A few very long stays can raise the average of a whole procedure. Show the average, the median and the bed days above the benchmark side by side.

## Data

**`stays`**

| Column | Type | Description |
|---|---|---|
| `stay_id` | INTEGER | hospital stay |
| `procedure` | TEXT | reason for the stay |
| `admitted_on` | DATE | admission |
| `discharged_on` | DATE | discharge, NULL while the patient is still here |

**`benchmarks`**

| Column | Type | Description |
|---|---|---|
| `procedure` | TEXT | reason for the stay |
| `expected_days` | INTEGER | usual length of stay |

## Requirements

- Use discharged patients only. Length of stay (LOS) = discharge − admission in days; a stay that begins and ends on the same day counts as **1**.
- `alos` = average LOS, 2 decimals. `median_los` = median (`PERCENTILE_CONT`), 1 decimal.
- `long_stays` = stays longer than **twice** the expected days. `excess_days` = Σ of the days above the expected number (never negative).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `procedure` | reason for the stay |
| 2 | `stays` | finished stays |
| 3 | `alos` | average length of stay |
| 4 | `median_los` | median length of stay |
| 5 | `expected_days` | benchmark |
| 6 | `long_stays` | unusually long stays |
| 7 | `excess_days` | bed days above the benchmark |

**Sorting:** By `excess_days` from high to low, then `procedure`.

## Example output on the sample data (4/4 rows)

| procedure | stays | alos | median_los | expected_days | long_stays | excess_days |
|---|---|---|---|---|---|---|
| Hip replacement | 12 | 9.08 | 8 | 7 | 2 | 34 |
| Appendectomy | 9 | 5.78 | 5 | 3 | 4 | 28 |
| Childbirth | 13 | 3.08 | 3 | 2 | 2 | 18 |
| Pneumonia | 9 | 6.44 | 5 | 6 | 1 | 12 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
