## Approach

1. Cast the timestamp to a date with `requested_at::date`.
2. `EXTRACT(ISODOW FROM ts)` returns Monday = 1 ... Sunday = 7 (unlike DOW, where Sunday = 0); 6 and 7 are the weekend.
3. Month start: `DATE_TRUNC('month', ts)::date`. Month end: month start + 1 month - 1 day, compared with the request date.
4. Date arithmetic: `date + INTERVAL '14 days'` for the payout, `DATE '2026-03-15' - date` gives whole days, and `FLOOR(days / 7.0)` gives weeks (FLOOR rounds negative values down, e.g. -5 days → -1 week).

## Reference query

```sql
SELECT
    trip_id,
    requested_at::date                                               AS request_date,
    EXTRACT(ISODOW FROM requested_at)::int                           AS iso_weekday,
    CASE WHEN EXTRACT(ISODOW FROM requested_at) IN (6, 7)
         THEN 'Weekend' ELSE 'Weekday' END                           AS day_type,
    EXTRACT(HOUR FROM requested_at)::int                             AS request_hour,
    DATE_TRUNC('month', requested_at)::date                          AS month_start,
    CASE WHEN requested_at::date = (DATE_TRUNC('month', requested_at)
                                    + INTERVAL '1 month' - INTERVAL '1 day')::date
         THEN 'Yes' ELSE 'No' END                                    AS is_month_end,
    (requested_at::date + INTERVAL '14 days')::date                  AS payout_date,
    DATE '2026-03-15' - requested_at::date                           AS days_to_cutoff,
    FLOOR((DATE '2026-03-15' - requested_at::date) / 7.0)::int       AS weeks_to_cutoff
FROM trips
WHERE city = 'Lumora'
ORDER BY requested_at, trip_id;
```

## Common mistakes

- EXTRACT(DOW) → Sunday becomes 0 instead of 7
- Integer division instead of FLOOR → -5 days gives 0 weeks instead of -1
- Month end = day 30 or 31 → wrong for 28-day February and for the 30th of 31-day months

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
