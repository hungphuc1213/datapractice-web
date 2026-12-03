## Approach

1. Deduplicate first: `ROW_NUMBER() OVER (PARTITION BY guest_id, hotel_id ORDER BY created_at, booking_id)` and keep `rn = 1` (the earliest booking of each guest at each hotel).
2. Clean every column with the techniques of the previous problems: names with TRIM / INITCAP / COALESCE, nationality with a mapping CASE, status with the synonym CASE, invalid rates → 0.
3. Parse the check-in date (two formats here) by extracting year / month / day and validating them before `make_date`.
4. Splitting the work into CTEs (dedupe → prepare → parse → final select) keeps each step easy to check.

## Reference query

```sql
WITH first_booking AS (
    -- 1) keep the earliest created record per (guest_id, hotel_id)
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY guest_id, hotel_id
            ORDER BY created_at ASC, booking_id ASC
        ) AS rn
    FROM bookings
    WHERE guest_id IS NOT NULL
      AND hotel_id IS NOT NULL
),

prepared AS (
    SELECT
        *,
        TRIM(check_in) AS t,
        CASE
            WHEN TRIM(check_in) ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' THEN 'ymd'
            WHEN TRIM(check_in) ~ '^[0-9]{2}/[0-9]{2}/[0-9]{4}$' THEN 'dmy'
        END AS fmt
    FROM first_booking
    WHERE rn = 1
),

date_parts AS (
    SELECT
        *,
        CASE fmt WHEN 'ymd' THEN substr(t, 1, 4)::INT WHEN 'dmy' THEN substr(t, 7, 4)::INT END AS y,
        CASE fmt WHEN 'ymd' THEN substr(t, 6, 2)::INT WHEN 'dmy' THEN substr(t, 4, 2)::INT END AS m,
        CASE fmt WHEN 'ymd' THEN substr(t, 9, 2)::INT WHEN 'dmy' THEN substr(t, 1, 2)::INT END AS d
    FROM prepared
)

SELECT
    booking_id,
    guest_id,
    -- 2) names
    COALESCE(INITCAP(NULLIF(TRIM(guest_name), '')), 'Unknown Guest') AS guest_name,
    -- 3) nationality
    CASE
        WHEN NULLIF(TRIM(nationality), '') IS NULL THEN 'Unknown'
        WHEN LOWER(REPLACE(TRIM(nationality), '.', ''))
             IN ('vietnam', 'viet nam', 'vn')                                THEN 'Vietnam'
        WHEN LOWER(REPLACE(TRIM(nationality), '.', ''))
             IN ('south korea', 'korea, south', 'republic of korea', 'kr')   THEN 'South Korea'
        WHEN LOWER(REPLACE(TRIM(nationality), '.', ''))
             IN ('japan', 'jp')                                              THEN 'Japan'
        ELSE TRIM(nationality)
    END AS nationality,
    hotel_id,
    -- 4) status
    CASE
        WHEN NULLIF(TRIM(booking_status), '') IS NULL                       THEN 'Unknown'
        WHEN LOWER(TRIM(booking_status)) IN ('confirmed', 'confirm')        THEN 'Confirmed'
        WHEN LOWER(TRIM(booking_status)) IN ('cancelled', 'canceled')       THEN 'Cancelled'
        WHEN LOWER(TRIM(booking_status)) IN ('no-show', 'no show')          THEN 'No-Show'
        WHEN LOWER(TRIM(booking_status)) IN ('checked out', 'checked-out')  THEN 'Checked Out'
        ELSE INITCAP(TRIM(booking_status))
    END AS booking_status,
    -- 5) rates
    CASE WHEN nightly_rate IS NULL OR nightly_rate < 0 THEN 0 ELSE nightly_rate END AS nightly_rate,
    -- 6) dates (nested CASE so make_date never sees an impossible date)
    CASE
        WHEN y IS NULL                                             THEN NULL
        WHEN y NOT BETWEEN 2000 AND 2099 OR m NOT BETWEEN 1 AND 12 THEN NULL
        WHEN d BETWEEN 1 AND EXTRACT(DAY FROM make_date(y, m, 1) + INTERVAL '1 month - 1 day')
            THEN make_date(y, m, d)
    END AS check_in
FROM date_parts;
```

## Common mistakes

- Keeps the smallest booking_id instead of the earliest created_at
- COALESCE(nightly_rate, 0) only → negative rates are not replaced by 0
- Deduplicates per guest instead of per (guest, hotel) → other hotels booked by the same guest are lost

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
