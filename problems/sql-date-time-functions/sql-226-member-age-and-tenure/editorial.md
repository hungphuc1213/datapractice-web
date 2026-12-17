## Approach

1. `AGE(later, earlier)` returns an interval in years, months and days that respects calendar months and leap years.
2. `EXTRACT(YEAR FROM AGE(...))` = completed years; total months = years × 12 + months.
3. `DATE - DATE` returns whole days as an integer.

## Reference query

```sql
WITH a AS (
    SELECT
        member_id,
        joined_on,
        EXTRACT(YEAR FROM AGE(DATE '2026-01-01', birth_date))::int AS age,
        AGE(DATE '2026-01-01', joined_on)                         AS tenure
    FROM members
)
SELECT
    member_id,
    age,
    CASE WHEN age < 25 THEN 'Under 25' WHEN age <= 34 THEN '25-34' ELSE '35+' END AS age_group,
    DATE '2026-01-01' - joined_on                                                   AS days_member,
    (EXTRACT(YEAR FROM tenure) * 12 + EXTRACT(MONTH FROM tenure))::int             AS member_months
FROM a
ORDER BY member_id;
```

## Common mistakes

- subtracts birth years: someone born on 2000-12-31 gets 26 instead of 25
- divides days by 365 and truncates: leap years shift birthdays
- member_months reads only the MONTH field of AGE and forgets the years

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
