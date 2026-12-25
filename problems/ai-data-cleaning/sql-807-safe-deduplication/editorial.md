## Approach

1. Normalise the key in a first step, then partition by the clean key.
2. PARTITION BY puts all NULLs in one group, so treat them apart.
3. Make the ordering deterministic with record_id as the tie-breaker.

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Write SQL that removes duplicate customers by e-mail and keeps the latest record.
Two e-mails that differ only by capitals or spaces are the same customer. Records without an e-mail cannot be compared: keep all of them.
```

## Reference query

```sql
WITH k AS (
    SELECT record_id, LOWER(TRIM(email)) AS email_key, city, updated_at
    FROM customers_raw
),
r AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY email_key ORDER BY updated_at DESC, record_id DESC) AS rn
    FROM k
)
SELECT record_id, email_key, city, updated_at
FROM r
WHERE rn = 1 OR email_key IS NULL
ORDER BY record_id;
```

## Common mistakes

- partitions by the raw e-mail and merges all records without an e-mail
- removes the customers without an e-mail

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
