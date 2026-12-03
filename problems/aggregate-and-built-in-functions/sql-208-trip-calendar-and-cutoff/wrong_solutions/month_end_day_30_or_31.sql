-- Expected verdict: WA
-- Bug: month end = day 30 or 31 -> wrong for 28-day February and for the 30th of 31-day months
-- Bug (vi): Cuối tháng = ngày 30 hoặc 31 → sai với tháng Hai 28 ngày và ngày 30 của tháng 31 ngày
SELECT trip_id, requested_at::date AS request_date,
       EXTRACT(ISODOW FROM requested_at)::int AS iso_weekday,
       CASE WHEN EXTRACT(ISODOW FROM requested_at) IN (6, 7) THEN 'Weekend' ELSE 'Weekday' END AS day_type,
       EXTRACT(HOUR FROM requested_at)::int AS request_hour,
       DATE_TRUNC('month', requested_at)::date AS month_start,
       CASE WHEN EXTRACT(DAY FROM requested_at) IN (30, 31) THEN 'Yes' ELSE 'No' END AS is_month_end,
       (requested_at::date + INTERVAL '14 days')::date AS payout_date,
       DATE '2026-03-15' - requested_at::date AS days_to_cutoff,
       FLOOR((DATE '2026-03-15' - requested_at::date) / 7.0)::int AS weeks_to_cutoff
FROM trips
WHERE city = 'Lumora'
ORDER BY requested_at, trip_id;
