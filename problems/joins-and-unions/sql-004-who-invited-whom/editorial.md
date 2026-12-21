## Approach

1. The inviter is another row of the same table, so join `riders` to itself with two aliases: `p` (the rider) and `inv` (the inviter).
2. Join condition: the rider's `invited_by` equals the inviter's `rider_id` (`p.invited_by = inv.rider_id`). Reversing it would return the people the rider invited.
3. Use `LEFT JOIN` so riders without an inviter, or with an inviter that no longer exists, stay in the result with `inviter_name` = NULL.

## Reference query

```sql
SELECT
    p.rider_id,
    p.rider_name AS rider_name,
    inv.rider_name AS inviter_name
FROM riders p
LEFT JOIN riders inv
    ON p.invited_by = inv.rider_id;
```

## Common mistakes

- INNER JOIN → riders without an inviter disappear
- Reversed join condition (p.rider_id = inv.invited_by) → returns the people a rider invited, not their inviter

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
