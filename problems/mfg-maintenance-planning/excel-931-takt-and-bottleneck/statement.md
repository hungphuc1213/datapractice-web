# Takt Time and the Bottleneck

> Topic: **Maintenance and Planning** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. The manager wants to buy a second paint cabin. First find out which station really limits the line.

## Data

**Sheet `stations`** — 6 stations in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `station` | text | Station |
| B | `cycle_s` | number (integer) | Seconds per bicycle at one workplace |
| C | `workplaces` | number (integer) | Parallel workplaces |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `available_min` | number (integer) | Working minutes per day |
| B | `demand` | number (integer) | Bicycles ordered per day |

## Answer sheet

Fill the highlighted cells **A2:E7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `stations`; `station` is a reference to `stations!A2`, `stations!A3`…

## Requirements

- `effective_cycle_s` = `cycle_s` ÷ `workplaces`.
- `capacity` = `available_min` × 60 ÷ effective cycle, rounded **down**.
- `load` = effective cycle ÷ takt time (`available_min` × 60 ÷ `demand`). `role`: longest cycle → `Bottleneck`; load above 1 → `Too slow`; otherwise `OK`.

## Output

Answer table (range A1:E7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `station` | Station |
| 2 | `effective_cycle_s` | seconds per bicycle at the station, 1 decimal |
| 3 | `capacity` | bicycles per day, rounded down |
| 4 | `load` | effective cycle ÷ takt time, 3 decimals |
| 5 | `role` | Bottleneck, Too slow or OK |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| station | effective_cycle_s | capacity | load | role |
|---|---|---|---|---|
| Weld | 69.5 | 388 | 0.695 | OK |
| Paint | 47 | 574 | 0.47 | OK |
| Wheels | 78 | 346 | 0.78 | OK |
| Brakes | 49 | 551 | 0.49 | OK |
| Final assembly | 109 | 247 | 1.09 | Bottleneck |
| Inspection | 77 | 350 | 0.77 | OK |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `MAX`, `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
