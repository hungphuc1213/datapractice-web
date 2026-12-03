## Approach

1. Clean each text column in a CTE so the cleaned values can be reused: `TRIM` removes outer spaces, `REGEXP_REPLACE(x, '\s+', ' ', 'g')` collapses inner spaces, `INITCAP` fixes letter case.
2. Plate: trim, upper-case, and remove dots with `REPLACE(..., '.', '')`.
3. Vehicle model: turn an empty string into NULL with `NULLIF(..., '')` so it can be labelled 'Unknown' later.
4. In the final SELECT compute `LENGTH(full_name)` on the **cleaned** name and build the label with `||`, using `COALESCE(vehicle_model, 'Unknown')` (concatenating NULL gives NULL).

## Reference query

```sql
WITH cleaned AS (
    SELECT
        driver_id,
        INITCAP(REGEXP_REPLACE(TRIM(full_name), '\s+', ' ', 'g'))                     AS full_name,
        REPLACE(UPPER(TRIM(plate_number)), '.', '')                                    AS plate,
        INITCAP(NULLIF(REGEXP_REPLACE(TRIM(vehicle_model), '\s+', ' ', 'g'), ''))     AS vehicle_model
    FROM drivers
    WHERE home_city = 'Lumora'
)
SELECT
    driver_id,
    full_name,
    plate,
    vehicle_model,
    LENGTH(full_name)                                AS name_length,
    plate || ' - ' || COALESCE(vehicle_model, 'Unknown') AS card_label
FROM cleaned;
```

## Common mistakes

- No NULLIF → a blank model becomes '' instead of NULL and the label loses 'Unknown'
- || without COALESCE → card_label is NULL when the model is missing
- LENGTH of the raw full_name → extra spaces are counted

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
