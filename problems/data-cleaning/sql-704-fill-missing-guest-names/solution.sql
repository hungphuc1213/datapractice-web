SELECT
    booking_id,
    COALESCE(INITCAP(NULLIF(TRIM(guest_name), '')), 'Unknown Guest') AS guest_name,
    CASE
        WHEN NULLIF(TRIM(guest_name), '') IS NULL THEN 1
        ELSE 0
    END AS name_filled
FROM bookings;
