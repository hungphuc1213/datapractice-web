## Approach

1. `COALESCE(a, b, c)` returns the first argument that is not NULL.
2. `NULLIF(TRIM(email), '')` returns NULL when the email is blank, so COALESCE moves on to the phone.
3. A constant as the last argument is the fallback.

## Reference query

```sql
SELECT
    lead_id,
    COALESCE(NULLIF(TRIM(email), ''), phone, 'no contact') AS contact,
    COALESCE(source, 'Unknown')                       AS source
FROM leads
ORDER BY lead_id;
```

## Common mistakes

- keeps a blank email as the contact
- tries the phone before the email
- joins email and phone with ||: one NULL makes the whole contact NULL

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
