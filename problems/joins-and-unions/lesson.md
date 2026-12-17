# Combining Tables: JOIN & UNION

Business data is split across tables: riders in one, rides in another, stations in a third. **Joins** put columns side by side by matching keys; **unions** stack rows on top of each other. Choosing the wrong join is the most common reason a query returns "almost right" numbers.

Example tables:

`riders`

| rider_id | name | invited_by |
|---|---|---|
| 1 | An | NULL |
| 2 | Binh | 1 |
| 3 | Chi | 1 |
| 4 | Dung | 2 |

`rides`

| ride_id | rider_id | station_id | fare | status |
|---|---|---|---|---|
| 10 | 1 | S1 | 30 | completed |
| 11 | 1 | S2 | 25 | completed |
| 12 | 2 | S1 | 40 | cancelled |
| 13 | 9 | S2 | 20 | completed |

(rider 9 does not exist in `riders`; Chi and Dung never rode.)

## 1. INNER JOIN: only matches

![Rows kept by INNER JOIN, LEFT JOIN and an anti-join](/lessons/joins-and-unions/join-types.svg)

```sql
SELECT r.name, d.ride_id, d.fare
FROM riders AS r
JOIN rides  AS d ON d.rider_id = r.rider_id;
```

Returns rides 10, 11, 12. Chi and Dung (no rides) and ride 13 (unknown rider) disappear.

## 2. LEFT JOIN: keep every row of the left table

```sql
SELECT r.name, COUNT(d.ride_id) AS rides, COALESCE(SUM(d.fare), 0) AS spend
FROM riders AS r
LEFT JOIN rides AS d ON d.rider_id = r.rider_id
GROUP BY r.name;
```

| name | rides | spend |
|---|---|---|
| An | 2 | 55 |
| Binh | 1 | 40 |
| Chi | 0 | 0 |
| Dung | 0 | 0 |

- Count `COUNT(d.ride_id)`, not `COUNT(*)`: an unmatched rider still produces one row full of NULL, and `COUNT(*)` would count it as 1.
- `COALESCE(SUM(...), 0)` turns "no rides" into 0 when the statement wants 0.

### The WHERE trap

```sql
-- Wrong: the WHERE on the right table removes Chi and Dung again (their status is NULL)
FROM riders r LEFT JOIN rides d ON d.rider_id = r.rider_id
WHERE d.status = 'completed'

-- Right: put the right-table condition inside ON
FROM riders r LEFT JOIN rides d ON d.rider_id = r.rider_id AND d.status = 'completed'
```

## 3. Anti-join: rows with NO match

"Riders who never completed a ride":

```sql
SELECT r.rider_id, r.name
FROM riders r
LEFT JOIN rides d ON d.rider_id = r.rider_id AND d.status = 'completed'
WHERE d.ride_id IS NULL;            -- Binh, Chi, Dung

-- Same result, often clearer:
SELECT r.rider_id, r.name
FROM riders r
WHERE NOT EXISTS (
  SELECT 1 FROM rides d WHERE d.rider_id = r.rider_id AND d.status = 'completed'
);
```

Avoid `NOT IN (SELECT rider_id …)` when that column can be NULL: one NULL makes the whole result empty.

## 4. RIGHT and FULL OUTER JOIN

- `RIGHT JOIN` = LEFT JOIN with the tables swapped (most people just reorder and use LEFT).
- `FULL OUTER JOIN` keeps unmatched rows from **both** sides. Useful to compare two lists, for example budget vs actual spend:

```sql
SELECT COALESCE(b.station_id, s.station_id) AS station_id,
       COALESCE(b.budget, 0) AS budget,
       COALESCE(s.spend, 0)  AS spend
FROM budget b
FULL OUTER JOIN spend s ON s.station_id = b.station_id;
```

## 5. Fan-out: aggregate before you join

If one station has 3 budget lines and 5 spend lines, joining them directly gives 3 × 5 = 15 rows and every SUM is inflated. Aggregate each side to one row per key first:

![Fan-out multiplies rows after a one-to-many join](/lessons/joins-and-unions/fan-out.svg)

```sql
WITH b AS (SELECT station_id, SUM(amount) AS budget FROM budget_lines GROUP BY station_id),
     s AS (SELECT station_id, SUM(amount) AS spend  FROM spend_lines  GROUP BY station_id)
SELECT b.station_id, b.budget, COALESCE(s.spend, 0) AS spend
FROM b LEFT JOIN s USING (station_id);
```

Quick check: `COUNT(*)` before and after a join. If it grows unexpectedly, you have a fan-out.

## 6. SELF JOIN: a table joined to itself

"Who invited whom" uses `riders` twice with different aliases:

```sql
SELECT r.name AS rider, i.name AS invited_by
FROM riders r
LEFT JOIN riders i ON i.rider_id = r.invited_by;
```

| rider | invited_by |
|---|---|
| An | NULL |
| Binh | An |
| Chi | An |
| Dung | Binh |

For chains of any depth (An → Binh → Dung) you need a recursive CTE (`WITH RECURSIVE`), covered in the next topic.

## 7. CROSS JOIN: every combination

A CROSS JOIN builds a full grid, for example every station type × every week, so that weeks with no rides still show 0:

```sql
WITH weeks AS (SELECT generate_series(DATE '2026-03-02', DATE '2026-03-23', INTERVAL '7 days')::date AS week)
SELECT t.station_type, w.week, COUNT(d.ride_id) AS rides
FROM (SELECT DISTINCT station_type FROM stations) t
CROSS JOIN weeks w
LEFT JOIN stations s ON s.station_type = t.station_type
LEFT JOIN rides d ON d.station_id = s.station_id AND DATE_TRUNC('week', d.started_at)::date = w.week
GROUP BY t.station_type, w.week;
```

Pattern: **grid (CROSS JOIN) → LEFT JOIN the facts → COUNT/COALESCE**.

## 8. UNION vs UNION ALL

Stack results with the **same number of columns and compatible types**:

```sql
SELECT rider_id, 'app'   AS channel, fare FROM app_rentals
UNION ALL
SELECT rider_id, 'kiosk' AS channel, fare FROM kiosk_rentals;
```

- `UNION ALL` keeps every row (fast, what you want for totals).
- `UNION` removes duplicate rows. Two identical 20k rentals would be counted once: a silent bug when summing.
- Column names come from the first SELECT; `ORDER BY` goes at the very end.

## Checklist

- Which rows must survive? Only matches → INNER; all of table A → LEFT from A.
- Right-table filters inside `ON` for LEFT JOIN; count a right-table column.
- Need "no match"? LEFT JOIN … IS NULL or NOT EXISTS.
- Row count jumped? Aggregate before joining.
- Stacking rows? UNION ALL unless you really need de-duplication.
