## Approach

1. Ignore bookings without a `guest_id` (walk-in and agency bookings).
2. Number each guest's bookings from the earliest: `ROW_NUMBER() OVER (PARTITION BY guest_id ORDER BY created_at, booking_id)`; booking_id breaks ties.
3. Keep `rn = 1`. ROW_NUMBER guarantees exactly one row per guest; RANK could keep two tied rows.

## Reference query

```sql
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
```

## Common mistakes

- Does not drop NULL guest_id → an extra row for bookings without an account
- RANK() ordered by created_at only → both bookings are kept when two share the earliest created_at
- Treats the smallest booking_id as the first record → late-arriving rows with an earlier created_at are missed

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
