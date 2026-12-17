-- Expected verdict: WA
-- Bug: member_months reads only the MONTH field of AGE and forgets the years
-- Bug (vi): member_months chỉ đọc phần MONTH của AGE, quên phần năm
SELECT member_id, EXTRACT(YEAR FROM AGE(DATE '2026-01-01', birth_date))::int AS age,
       CASE WHEN EXTRACT(YEAR FROM AGE(DATE '2026-01-01', birth_date)) < 25 THEN 'Under 25'
            WHEN EXTRACT(YEAR FROM AGE(DATE '2026-01-01', birth_date)) <= 34 THEN '25-34' ELSE '35+' END AS age_group,
       DATE '2026-01-01' - joined_on AS days_member,
       EXTRACT(MONTH FROM AGE(DATE '2026-01-01', joined_on))::int AS member_months
FROM members ORDER BY member_id;
