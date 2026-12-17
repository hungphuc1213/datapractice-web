## Approach

1. `REGEXP_REPLACE(phone, '[^0-9]', '', 'g')` deletes every character that is not a digit (`g` = all matches).
2. Replace only the leading 84: test `LIKE '84%'` and rebuild with `'0' || SUBSTRING(digits FROM 3)`.
3. Validate with LENGTH and a prefix test.

## Reference query

```sql
WITH p AS (
    SELECT lead_id, REGEXP_REPLACE(phone, '[^0-9]', '', 'g') AS digits
    FROM leads
    WHERE phone IS NOT NULL
), c AS (
    SELECT lead_id,
           CASE WHEN digits LIKE '84%' THEN '0' || SUBSTRING(digits FROM 3) ELSE digits END AS phone_clean
    FROM p
)
SELECT lead_id, phone_clean,
       CASE WHEN LENGTH(phone_clean) = 10 AND phone_clean LIKE '0%' THEN 'yes' ELSE 'no' END AS is_valid
FROM c
ORDER BY lead_id;
```

## Common mistakes

- keeps the 84 country code
- REPLACE removes every '84' in the number, not only the prefix
- removes only spaces, so '+' and brackets stay

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
