# Revenue for Every District

> Topic: **Combining Tables: JOIN & UNION** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PedalGo**, a city bike-sharing company. Riders unlock bikes at docking stations with the PedalGo app; every ride is logged with its fare. Each city is split into **districts** and every docking station belongs to a district. For the quarterly review the Network team wants one report row for **every** district, including districts that have no stations yet or whose stations never had a completed ride, so that weak districts are visible.

## Data

**`districts`**

| Column | Type | Description |
|---|---|---|
| `district_id` | INTEGER | District ID (primary key) |
| `district_name` | TEXT | District name (two districts in different cities can share a name) |
| `city` | TEXT | City |

**`stations`**

| Column | Type | Description |
|---|---|---|
| `station_id` | INTEGER | Station ID (primary key) |
| `station_name` | TEXT | Station name |
| `station_type` | TEXT | Type of area the station serves |
| `district_id` | INTEGER | District (FK → `districts.district_id`), may be NULL or point to a district that does not exist |

**`rides`**

| Column | Type | Description |
|---|---|---|
| `ride_id` | INTEGER | Ride ID (primary key, unique) |
| `rider_id` | INTEGER | Rider (FK → `riders.rider_id`), may be NULL (ride paid with a one-off guest pass) |
| `station_id` | INTEGER | Start station (FK → `stations.station_id`), may be NULL or point to a station that does not exist |
| `ride_date` | DATE | Ride date |
| `fare` | INTEGER | Fare in US cents, always > 0 |
| `ride_status` | TEXT | `'completed'` / `'cancelled'` / `'refunded'` |

## Requirements

- Return exactly **one row per district** in `districts` (group by `district_id`, not by name).
- Only **completed** rides count: `ride_status = 'completed'`.
- A ride belongs to a district through its station: `rides.station_id` → `stations.district_id` → `districts.district_id`.
- Rides that cannot be mapped to a district (NULL or unknown `station_id`, station with NULL or unknown `district_id`) are ignored. `rider_id` does not matter (guest-pass rides with a NULL `rider_id` still count).
- `station_count` = number of distinct stations in the district that have **at least one completed ride** (stations without any completed ride are not counted).
- `ride_count` = number of completed rides; `total_revenue` = sum of their `fare`. Rides that look identical but have different `ride_id` are separate rides.
- Districts without any completed ride must still appear with `0` in all three numbers (not NULL).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `district_id` | District ID |
| 2 | `district_name` | District name |
| 3 | `station_count` | Distinct stations with a completed ride |
| 4 | `ride_count` | Number of completed rides |
| 5 | `total_revenue` | Sum of `fare` of completed rides, 0 if none |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/5 rows)

| district_id | district_name | station_count | ride_count | total_revenue |
|---|---|---|---|---|
| 1 | Riverside | 2 | 4 | 97 |
| 2 | Old Town | 1 | 2 | 42 |
| 3 | Tech Park | 0 | 0 | 0 |
| 4 | University | 1 | 1 | 35 |
| 5 | Airport | 0 | 0 | 0 |

## Notes

- `a JOIN b RIGHT JOIN c` keeps every row of `c`; `c LEFT JOIN b LEFT JOIN a` is the same idea with the tables swapped. Think about where the `ride_status` filter goes: a condition in `WHERE` on a column of the optional side removes the rows the outer join kept.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
