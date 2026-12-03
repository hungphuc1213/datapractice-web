## Approach

1. A district can be in either table or in both, so use a `FULL JOIN` on `district_name`: it keeps unmatched rows from both sides.
2. The district name comes from whichever side exists: `COALESCE(b.district_name, a.district_name)`.
3. A missing side gives NULL, so replace it with 0: `COALESCE(b.budget, 0)`, `COALESCE(a.spend, 0)`.
4. Compute the variance from the cleaned values, otherwise NULL - number = NULL.

## Reference query

```sql
SELECT
    COALESCE(b.district_name, a.district_name)                  AS district_name,
    COALESCE(b.budget, 0)                                 AS budget,
    COALESCE(a.spend, 0)                           AS spend,
    COALESCE(a.spend, 0) - COALESCE(b.budget, 0)   AS variance
FROM maintenance_budget b
FULL JOIN maintenance_spend a
    ON b.district_name = a.district_name;
```

## Common mistakes

- FULL JOIN but selects b.district_name → NULL for districts that only exist in maintenance_spend
- LEFT JOIN → districts that only have spend are lost
- No COALESCE when computing variance → NULL

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
