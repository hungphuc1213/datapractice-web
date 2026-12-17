## Approach

1. `ILIKE` is the case-insensitive LIKE of PostgreSQL; `%` matches any text.
2. Contains → `'%nguyen%'`; starts with → `'facebook%'`.
3. Clean the displayed name with `INITCAP(TRIM(full_name))`.

## Reference query

```sql
SELECT lead_id, INITCAP(TRIM(full_name)) AS clean_name, source
FROM leads
WHERE full_name ILIKE '%nguyen%'
  AND source ILIKE 'facebook%'
ORDER BY lead_id;
```

## Common mistakes

- LIKE is case-sensitive: misses NGUYEN and facebook ads
- OR between the two conditions
- ILIKE for the name but plain LIKE for the source: misses 'facebook ads'

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
