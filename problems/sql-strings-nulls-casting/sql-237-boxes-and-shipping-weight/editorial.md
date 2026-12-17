## Approach

1. `CEIL(x)` rounds up; cast to numeric first so the division is not already truncated.
2. To round up to a half: multiply by 2, `CEIL`, divide by 2.
3. Protect the division with `NULLIF(…, 0)` for empty shipments.

## Reference query

```sql
WITH b AS (
    SELECT shipment_id, course_kits, kits_per_box, weight_kg,
           CEIL(course_kits::numeric / kits_per_box)::int AS boxes
    FROM shipments
)
SELECT
    shipment_id,
    boxes,
    CEIL(weight_kg * 2) / 2                                          AS billable_kg,
    ROUND(course_kits * 100.0 / NULLIF(boxes * kits_per_box, 0), 1)  AS fill_rate
FROM b
ORDER BY shipment_id;
```

## Common mistakes

- integer division rounds the boxes down
- ROUND instead of CEIL: 13 / 6 = 2.17 gives 2 boxes
- rounds the weight up to a whole kilogram

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
