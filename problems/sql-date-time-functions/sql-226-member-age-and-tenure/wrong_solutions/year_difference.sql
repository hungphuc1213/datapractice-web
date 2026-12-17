-- Expected verdict: WA
-- Bug: subtracts birth years: someone born on 2000-12-31 gets 26 instead of 25
-- Bug (vi): trừ năm sinh: người sinh 2000-12-31 thành 26 tuổi thay vì 25
SELECT member_id, (2026 - EXTRACT(YEAR FROM birth_date))::int AS age,
       CASE WHEN 2026 - EXTRACT(YEAR FROM birth_date) < 25 THEN 'Under 25'
            WHEN 2026 - EXTRACT(YEAR FROM birth_date) <= 34 THEN '25-34' ELSE '35+' END AS age_group,
       DATE '2026-01-01' - joined_on AS days_member,
       (EXTRACT(YEAR FROM AGE(DATE '2026-01-01', joined_on)) * 12 + EXTRACT(MONTH FROM AGE(DATE '2026-01-01', joined_on)))::int AS member_months
FROM members ORDER BY member_id;
