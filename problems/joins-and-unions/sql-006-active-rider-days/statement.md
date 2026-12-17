# Active Rider Days in January 2026

> Topic: **Combining Tables: JOIN & UNION** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

PedalGo logs bike unlocks from two sources: unlocks made with the app (`app_unlocks`) and unlocks made by tapping a PedalGo card on the dock (`card_unlocks`). A rider can unlock several bikes a day, with both methods.

## Data

**`app_unlocks`**

| Column | Type | Description |
|---|---|---|
| `rider_id` | INTEGER | Rider ID |
| `unlock_date` | DATE | Date of the unlock |

**`card_unlocks`**

| Column | Type | Description |
|---|---|---|
| `rider_id` | INTEGER | Rider ID |
| `unlock_date` | DATE | Date of the unlock |

## Requirements

- List the **distinct** (`rider_id`, `unlock_date`) pairs where the rider unlocked at least one bike (app or card), only in **January 2026** (from 2026-01-01 to 2026-01-31, both ends included).
- Each pair appears only once, even if the rider unlocked several bikes that day or used both methods.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `rider_id` | Rider ID |
| 2 | `unlock_date` | Unlock date |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/6 rows)

| rider_id | unlock_date |
|---|---|
| 11 | 2026-01-02 |
| 12 | 2026-01-02 |
| 12 | 2026-01-31 |
| 13 | 2026-01-15 |
| 13 | 2026-01-16 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
