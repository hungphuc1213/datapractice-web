# Bed Occupancy in June

> Course: **Healthcare Analytics** · Topic: **Beds and Length of Stay** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. Is a ward really full, or does it only feel that way? Many patients arrived in May and some are still in bed in July. Only the nights in June count.

## Data

**`stays`**

| Column | Type | Description |
|---|---|---|
| `stay_id` | INTEGER | hospital stay |
| `ward` | TEXT | ward |
| `admitted_on` | DATE | admission |
| `discharged_on` | DATE | discharge, NULL while the patient is still here |

**`wards`**

| Column | Type | Description |
|---|---|---|
| `ward` | TEXT | ward |
| `beds` | INTEGER | available beds |

## Requirements

- `patient_days` = nights spent in the ward from the night of 1 June to the night of 30 June 2026. The day of admission counts, the day of discharge does not.
- Cut stays that began before June or ended after it. A stay without a discharge date lasts beyond June.
- `avg_census` = patient days / 30. `occupancy_pct` = patient days / (beds × 30) × 100. Both with 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `ward` | ward |
| 2 | `beds` | available beds |
| 3 | `patient_days` | nights in June |
| 4 | `avg_census` | average patients per night |
| 5 | `occupancy_pct` | bed occupancy |

**Sorting:** By `occupancy_pct` from high to low, then `ward`.

## Example output on the sample data (4/4 rows)

| ward | beds | patient_days | avg_census | occupancy_pct |
|---|---|---|---|---|
| ICU | 8 | 224 | 7.5 | 93.3 |
| Internal | 24 | 635 | 21.2 | 88.2 |
| Surgery | 20 | 477 | 15.9 | 79.5 |
| Maternity | 14 | 161 | 5.4 | 38.3 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
