## Approach

1. Exact duplicates have the same value in every business column, so `GROUP BY` all of them except the id and `created_at` (a re-sent copy gets a new timestamp).
2. Keep groups with more than one row: `HAVING COUNT(*) > 1`.
3. The row to keep is the smallest id: `MIN(booking_id)`. List all ids with `STRING_AGG(booking_id::TEXT, ',' ORDER BY booking_id)`.
4. Compare the raw values: 'anna' and 'Anna' are different here because the task asks for exact copies.

## Reference query

```sql
SELECT
    MIN(booking_id)                                       AS keep_booking_id,
    COUNT(*)                                              AS copies,
    STRING_AGG(booking_id::TEXT, ',' ORDER BY booking_id) AS duplicate_booking_ids
FROM bookings
GROUP BY guest_id, guest_name, nationality, hotel_id, booking_status, nightly_rate, check_in
HAVING COUNT(*) > 1;
```

## Common mistakes

- Groups by guest_id and hotel_id only → different bookings of the same hotel count as duplicates
- Also groups by created_at → re-sent copies (a few seconds later) are not detected
- Compares name / nationality / status after LOWER(TRIM()) → rows that only differ in case or spaces are wrongly merged

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
