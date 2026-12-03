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
