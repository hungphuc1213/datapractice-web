# Pareto of Defects

> Course: **Manufacturing & Quality Analytics** · Topic: **Quality & SPC** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. The quality team wants to stop working on everything at once. Show which defects make up the first 80%.

## Data

**`defects`**

| Column | Type | Description |
|---|---|---|
| `defect_id` | INTEGER | case |
| `defect_type` | TEXT | type |
| `found_on` | DATE | date |

## Requirements

- Sort by number of cases, largest first; equal numbers alphabetically.
- `cumulative_pct` = running total / all cases × 100. Both percentages with 1 decimal.
- `priority` = `Focus` while the cumulative share **before** the row is below 80%, so the type that crosses the 80% still belongs to it. Otherwise `Later`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `defect_type` | type |
| 2 | `cases` | cases |
| 3 | `share_pct` | share |
| 4 | `cumulative_pct` | running share |
| 5 | `priority` | Focus or Later |

**Sorting:** By `cases` descending, then `defect_type`.

## Example output on the sample data (6/6 rows)

| defect_type | cases | share_pct | cumulative_pct | priority |
|---|---|---|---|---|
| Scratched paint | 23 | 40.4 | 40.4 | Focus |
| Loose bolt | 14 | 24.6 | 64.9 | Focus |
| Crooked wheel | 10 | 17.5 | 82.5 | Focus |
| Wrong label | 5 | 8.8 | 91.2 | Later |
| Bent rim | 3 | 5.3 | 96.5 | Later |
| Missing reflector | 2 | 3.5 | 100 | Later |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
