## Approach

1. `||` returns NULL as soon as one piece is NULL; `CONCAT` treats NULL as empty but keeps the separator you wrote.
2. `CONCAT_WS(sep, a, b)` puts `sep` only between the pieces that are not NULL.
3. `LENGTH` counts characters.

## Reference query

```sql
SELECT
    lead_id,
    CONCAT_WS(' - ', INITCAP(TRIM(full_name)), INITCAP(TRIM(city))) AS badge,
    LENGTH(INITCAP(TRIM(full_name)))                                 AS name_length
FROM leads
ORDER BY lead_id;
```

## Common mistakes

- || with a NULL city makes the whole badge NULL
- CONCAT keeps ' - ' even when the city is NULL
- measures the raw name with its spaces

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
