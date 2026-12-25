## Approach

1. Aggregate purchases and production before joining.
2. Check: price variance + usage variance = actual cost − standard cost.

## Reference query

```sql
WITH u AS (SELECT SUM(units) AS units FROM production),
a AS (SELECT material, SUM(kg) AS kg, SUM(kg * price_per_kg) AS cost FROM purchases GROUP BY material)
SELECT s.material, a.cost AS actual_cost, ROUND(u.units * s.kg_per_unit * s.std_price, 0) AS standard_cost,
       ROUND(a.cost - a.kg * s.std_price, 0) AS price_variance, ROUND((a.kg - u.units * s.kg_per_unit) * s.std_price, 0) AS usage_variance
FROM standards s JOIN a ON a.material = s.material CROSS JOIN u ORDER BY s.material;
```

## Common mistakes

- uses the plain average of the prices, ignoring how much was bought
- values the extra quantity at the actual price, so the two parts no longer add up

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
