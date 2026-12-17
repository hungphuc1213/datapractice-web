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
