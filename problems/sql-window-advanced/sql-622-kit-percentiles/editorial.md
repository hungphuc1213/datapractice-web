## Approach

1. `PERCENT_RANK() = (rank − 1) / (rows − 1)`; `CUME_DIST() = rows with a value ≤ current / rows`. Both treat ties equally.
2. They return double precision: cast to numeric before ROUND with decimals.
3. Compute them in a CTE, then derive the flag.

## Reference query

```sql
WITH r AS (
    SELECT kit_id, cuisine, orders,
           PERCENT_RANK() OVER (PARTITION BY cuisine ORDER BY orders) AS pr,
           CUME_DIST()    OVER (PARTITION BY cuisine ORDER BY orders) AS cd
    FROM kits
)
SELECT kit_id, cuisine, orders,
       ROUND(pr::numeric, 3) AS pct_rank,
       ROUND(cd::numeric, 3) AS cume_dist,
       CASE WHEN cd > 0.75 THEN 'yes' ELSE 'no' END AS top_quartile
FROM r
ORDER BY cuisine, orders, kit_id;
```

## Common mistakes

- RANK / COUNT is not PERCENT_RANK (it never reaches 0)
- ROW_NUMBER / COUNT splits ties, so tied kits get different values
- ranks across the whole menu instead of within the cuisine

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
