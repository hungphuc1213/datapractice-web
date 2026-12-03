## Approach

1. Start from `suppliers` and select the four requested columns.
2. Large means strictly more than 200 employees: `employees > 200` (a supplier with exactly 200 is excluded).
3. Outside the Coastal region: `region <> 'Coastal'`.
4. Both conditions must hold, so join them with `AND`.

## Reference query

```sql
SELECT
    supplier_id,
    supplier_name,
    region,
    employees
FROM suppliers
WHERE employees > 200
  AND region <> 'Coastal';
```

## Common mistakes

- Uses >= → suppliers with exactly 200 employees slip in
- Forgets the region condition → Coastal suppliers appear
- OR instead of AND → small non-Coastal suppliers appear too

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
