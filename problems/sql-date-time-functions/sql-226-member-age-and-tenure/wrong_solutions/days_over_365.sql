-- Expected verdict: WA
-- Bug: divides days by 365 and truncates: leap years shift birthdays
-- Bug (vi): chia số ngày cho 365 rồi cắt: năm nhuận làm lệch ngày sinh
SELECT member_id, ((DATE '2026-01-01' - birth_date) / 365)::int AS age,
       CASE WHEN (DATE '2026-01-01' - birth_date) / 365 < 25 THEN 'Under 25'
            WHEN (DATE '2026-01-01' - birth_date) / 365 <= 34 THEN '25-34' ELSE '35+' END AS age_group,
       DATE '2026-01-01' - joined_on AS days_member,
       (EXTRACT(YEAR FROM AGE(DATE '2026-01-01', joined_on)) * 12 + EXTRACT(MONTH FROM AGE(DATE '2026-01-01', joined_on)))::int AS member_months
FROM members ORDER BY member_id;
