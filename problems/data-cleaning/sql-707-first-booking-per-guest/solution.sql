WITH ranked AS (
    SELECT
        guest_id,
        booking_id,
        hotel_id,
        created_at,
        ROW_NUMBER() OVER (
            PARTITION BY guest_id
            ORDER BY created_at ASC, booking_id ASC   -- booking_id breaks ties
        ) AS rn
    FROM bookings
    WHERE guest_id IS NOT NULL
)

SELECT
    guest_id,
    booking_id,
    hotel_id,
    created_at
FROM ranked
WHERE rn = 1;
