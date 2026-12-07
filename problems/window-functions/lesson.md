# Window Functions

`GROUP BY` collapses rows: one row per group. A **window function** computes across a group of rows but **keeps every row**. That is how you put "this track's streams" next to "the genre average", rank tracks, compute running totals or compare with the previous release.

Example table `tracks`:

| track_id | artist | genre | released | streams |
|---|---|---|---|---|
| 1 | Mai | pop | 2021-03-01 | 500 |
| 2 | Mai | pop | 2022-06-10 | 800 |
| 3 | Mai | pop | 2024-01-05 | 800 |
| 4 | Long | rock | 2020-09-01 | 300 |
| 5 | Long | rock | 2023-02-14 | 900 |

## 1. Anatomy

![GROUP BY collapses rows, a window keeps them](/lessons/window-functions/window-vs-group-by.svg)

```sql
function(...) OVER (
  PARTITION BY ...   -- groups (optional): restart for each group
  ORDER BY ...       -- order inside the group (needed for ranks, LAG, running totals)
  ROWS BETWEEN ...   -- frame (optional): which rows around the current one
)
```

## 2. Aggregates as windows

```sql
SELECT track_id, genre, streams,
       AVG(streams) OVER ()                    AS catalog_avg,  -- whole table
       AVG(streams) OVER (PARTITION BY genre)  AS genre_avg,
       streams - AVG(streams) OVER (PARTITION BY genre) AS vs_genre
FROM tracks;
```

| track_id | genre | streams | catalog_avg | genre_avg | vs_genre |
|---|---|---|---|---|---|
| 1 | pop | 500 | 660 | 700 | -200 |
| 4 | rock | 300 | 660 | 600 | -300 |

`OVER ()` = the whole result. Compare with GROUP BY: here you keep all 5 rows.

Share of group: `100.0 * streams / SUM(streams) OVER (PARTITION BY genre)`.

## 3. Ranking: ROW_NUMBER, RANK, DENSE_RANK

Pop tracks by streams DESC (800, 800, 500):

![ROW_NUMBER, RANK and DENSE_RANK on ties](/lessons/window-functions/ranking-ties.svg)

| streams | ROW_NUMBER | RANK | DENSE_RANK |
|---|---|---|---|
| 800 | 1 | 1 | 1 |
| 800 | 2 | 1 | 1 |
| 500 | 3 | 3 | 2 |

- `ROW_NUMBER`: always unique (ties broken arbitrarily unless you add a tie-break column).
- `RANK`: ties share a rank, then a gap (1, 1, 3), like a sports table.
- `DENSE_RANK`: ties share a rank, no gap (1, 1, 2).

```sql
SELECT genre, track_id, streams,
       DENSE_RANK() OVER (PARTITION BY genre ORDER BY streams DESC) AS rnk
FROM tracks;
```

Top-N per group: compute the rank in a CTE, then `WHERE rnk <= 2` outside (window functions run after WHERE).

`NTILE(4) OVER (ORDER BY streams)` splits rows into 4 buckets (quartiles).

## 4. LAG and LEAD: previous / next row

```sql
SELECT artist, track_id, released,
       LAG(released) OVER (PARTITION BY artist ORDER BY released) AS prev_release,
       EXTRACT(YEAR FROM AGE(released, LAG(released) OVER (PARTITION BY artist ORDER BY released))) AS years_since_prev
FROM tracks;
```

| artist | track_id | released | prev_release |
|---|---|---|---|
| Mai | 1 | 2021-03-01 | NULL |
| Mai | 2 | 2022-06-10 | 2021-03-01 |
| Mai | 3 | 2024-01-05 | 2022-06-10 |

- First row of each partition: NULL. `LAG(x, 1, 0)` gives a default.
- `LEAD` looks forward. Change vs previous: `x - LAG(x) OVER (…)`.

## 5. Running totals and moving averages

With `ORDER BY` inside OVER, an aggregate becomes cumulative:

```sql
SELECT artist, released, streams,
       SUM(streams) OVER (PARTITION BY artist ORDER BY released) AS running_streams
FROM tracks;
```

Mai: 500, 1300, 2100.

**Frame trap:** the default frame with ORDER BY is `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`. With `RANGE`, rows that **tie** on the ORDER BY value are included together, so two releases on the same day get the same running total. Use `ROWS` for strict row-by-row:

```sql
-- 3-month moving average (current month + 2 previous rows)
AVG(streams) OVER (PARTITION BY genre ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
```

The first rows average fewer values (1, then 2). If the statement wants NULL until 3 months exist, check `COUNT(*) OVER (same frame) = 3`.

## 6. FIRST_VALUE, LAST_VALUE

```sql
SELECT genre, track_id, streams,
       FIRST_VALUE(track_id) OVER (PARTITION BY genre ORDER BY streams DESC) AS top_track,
       LAST_VALUE(track_id) OVER (PARTITION BY genre ORDER BY streams DESC
                                  ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS bottom_track
FROM tracks;
```

`LAST_VALUE` needs the full frame, otherwise it just returns the current row. Often simpler: `MIN`/`MAX` over the partition, or `FIRST_VALUE` with the opposite order.

## 7. Where window functions run

Order: FROM → WHERE → GROUP BY → HAVING → **window functions** → SELECT list → ORDER BY → LIMIT.

So you can apply a window **on top of** a GROUP BY (for example rank genres by their total streams):

```sql
SELECT genre, SUM(streams) AS total,
       RANK() OVER (ORDER BY SUM(streams) DESC) AS genre_rank
FROM tracks
GROUP BY genre;
```

And you cannot filter on a window in WHERE/HAVING: wrap it in a CTE.

## Checklist

- Need every row kept? Window, not GROUP BY.
- Right `PARTITION BY` (per artist? per genre?) and `ORDER BY` (by date? by streams DESC?).
- Ties: ROW_NUMBER vs RANK vs DENSE_RANK as the statement defines.
- Running / moving: `ROWS` frame when dates can tie or when you need "last N rows".
- Filtering on the window result? CTE first.
