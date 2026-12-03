# Service Zone Density by City

> Topic: **Master Aggregate & Built-in Functions** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ZipRide, a fictional ride-hailing company. Each city is split into service zones; the `city_zones` table was typed in by the operations team, so city names are messy. The expansion team wants a fact box per city about its service zones. The `city` values must be normalised first.

## Data

**`city_zones`**

| Column | Type | Description |
|---|---|---|
| `zone_id` | INTEGER | Zone ID (primary key) |
| `city` | TEXT | City name as typed by the operations team: mixed case, extra spaces; may be NULL or blank |
| `zone_name` | TEXT | Zone name |
| `area_km2` | NUMERIC(8,2) | Zone area in km², `>= 0` (0 for zones whose area has not been surveyed yet) |
| `population` | INTEGER | Residents living in the zone, always `> 0` |
| `launch_year` | INTEGER | Year ZipRide started serving the zone, may be NULL (not launched yet) |

## Requirements

- **Normalise** `city`: remove leading/trailing spaces, collapse any run of whitespace inside into a single space, then apply title case (`INITCAP`). If the result is NULL or an empty string, use `'Unknown'`. Example: `'  kessel  BAY '` → `'Kessel Bay'`. Group by this normalised value.
- `zone_count`: number of zones in the group.
- `total_population`: sum of `population`.
- `density_per_km2`: **total** population divided by **total** area of the group (ratio of the two sums, not an average of per-zone densities), rounded to **2 decimals**. If the total area is 0, return **NULL**.
- `avg_side_km`: average over the group of `SQRT(area_km2)` (side of a square with that area), rounded to **2 decimals**.
- `max_pop_digits`: the largest number of digits of `population` in the group (e.g. 120050 has 6 digits). Hint: `LENGTH(population::text)` or `FLOOR(LOG(population)) + 1` (`LOG` is base 10).
- `launched_2025_plus`: number of zones of the group with `launch_year >= 2025`. NULL `launch_year` does not count. 0 when none.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | Normalised city |
| 2 | `zone_count` | Zones |
| 3 | `total_population` | Sum of population |
| 4 | `density_per_km2` | Residents per km², 2 decimals, NULL if total area is 0 |
| 5 | `avg_side_km` | Average SQRT(area_km2), 2 decimals |
| 6 | `max_pop_digits` | Max digits of population |
| 7 | `launched_2025_plus` | Zones with launch_year >= 2025 |

**Sorting:** `zone_count` descending, then `city` ascending.

## Example output on the sample data (5/5 rows)

| city | zone_count | total_population | density_per_km2 | avg_side_km | max_pop_digits | launched_2025_plus |
|---|---|---|---|---|---|---|
| Lumora | 4 | 270850 | 5672.25 | 3.02 | 6 | 1 |
| Brightwater | 2 | 44450 | 4938.89 | 1.50 | 5 | 1 |
| Kessel Bay | 2 | 40700 | 1829.21 | 3.25 | 5 | 1 |
| Northfield | 1 | 120 | NULL | 0.00 | 3 | 1 |
| Unknown | 1 | 1500 | 666.67 | 1.50 | 4 | 0 |

## Notes

- `REGEXP_REPLACE(s, '\s+', ' ', 'g')` collapses repeated whitespace.
- `NULLIF(total_area, 0)` avoids a division-by-zero error.
- `COUNT(CASE WHEN ... THEN 1 ELSE 0 END)` counts every row - `COUNT` only skips NULLs.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
