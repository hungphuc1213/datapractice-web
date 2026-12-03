-- Expected verdict: WA
-- Bug: Forgets the 'Unknown' rule -> NULL and blank statuses form their own groups
-- Bug (vi): Quên quy tắc 'Unknown' → trạng thái NULL và rỗng tạo thành nhóm riêng
SELECT
    CASE
        WHEN LOWER(TRIM(booking_status)) IN ('confirmed', 'confirm') THEN 'Confirmed'
        WHEN LOWER(TRIM(booking_status)) IN ('cancelled', 'canceled') THEN 'Cancelled'
        WHEN LOWER(TRIM(booking_status)) IN ('no-show', 'no show') THEN 'No-Show'
        WHEN LOWER(TRIM(booking_status)) IN ('checked out', 'checked-out') THEN 'Checked Out'
        ELSE INITCAP(TRIM(booking_status))
    END AS status_clean,
    COUNT(*) AS booking_count
FROM bookings
GROUP BY 1;
