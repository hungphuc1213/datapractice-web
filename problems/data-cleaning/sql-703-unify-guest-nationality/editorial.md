## Approach

1. Normalise before comparing: `LOWER(REPLACE(TRIM(nationality), '.', ''))` removes spaces, dots and letter case ('V.N.' → 'vn').
2. Map every spelling of the same country to one name with `CASE ... IN (...)`: Vietnam, South Korea, Japan.
3. Values that are not mapped stay exactly as they were (`ELSE nationality`), they are not turned into 'Other'.

## Reference query

```sql
SELECT
    booking_id,
    nationality,
    CASE
        WHEN LOWER(REPLACE(TRIM(nationality), '.', ''))
             IN ('vietnam', 'viet nam', 'vn')                                THEN 'Vietnam'
        WHEN LOWER(REPLACE(TRIM(nationality), '.', ''))
             IN ('south korea', 'korea, south', 'republic of korea', 'kr')   THEN 'South Korea'
        WHEN LOWER(REPLACE(TRIM(nationality), '.', ''))
             IN ('japan', 'jp')                                              THEN 'Japan'
        ELSE nationality
    END AS nationality_clean
FROM bookings;
```

## Common mistakes

- Does not remove dots → 'K.R.' and 'V.N.' stay untouched
- Replaces every unmapped value with 'Other' instead of leaving it untouched
- Normalizes without TRIM → ' vietnam ' and ' KOREA, SOUTH' are not recognised

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
