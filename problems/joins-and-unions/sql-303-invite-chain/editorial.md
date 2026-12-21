## Approach

1. Join `riders` to itself three times with different aliases: `inv` = the inviter, `ginv` = the inviter's inviter, `invitee` = people this rider invited.
2. Each level starts from the previous one: `p.invited_by = inv.rider_id`, then `inv.invited_by = ginv.rider_id`.
3. All joins are LEFT JOINs so every rider stays, even without an (existing) inviter.
4. Group by the rider and the two names, and count invitees with `COUNT(invitee.rider_id)` so riders who invited nobody get 0.

## Reference query

```sql
SELECT
    p.rider_id,
    p.rider_name,
    inv.rider_name       AS inviter_name,
    ginv.rider_name      AS grand_inviter_name,
    COUNT(invitee.rider_id)  AS direct_invite_count
FROM riders p
LEFT JOIN riders inv                  -- level 1: who invited p
    ON p.invited_by = inv.rider_id
LEFT JOIN riders ginv                 -- level 2: who invited p's inviter
    ON inv.invited_by = ginv.rider_id
LEFT JOIN riders invitee                  -- people p invited directly
    ON invitee.invited_by = p.rider_id
GROUP BY p.rider_id, p.rider_name, inv.rider_name, ginv.rider_name;
```

## Common mistakes

- COUNT(*) instead of COUNT(invitee.rider_id) → riders who invited nobody get 1
- Second self join uses p.invited_by instead of inv.invited_by → grand_inviter_name repeats the inviter
- INNER JOIN for the inviter's inviter → riders whose inviter has no (existing) inviter disappear

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
