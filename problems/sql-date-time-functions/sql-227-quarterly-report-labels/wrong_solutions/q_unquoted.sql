-- Expected verdict: WA
-- Bug: writes `'YYYY-QQ'`: the second Q is also a quarter pattern (`2025-44`)
-- Bug (vi): viết `'YYYY-QQ'`: chữ Q thứ hai cũng là mẫu quý (`2025-44`)
SELECT TO_CHAR(ordered_at, 'YYYY-QQ') AS quarter_label, DATE_TRUNC('quarter', ordered_at)::date AS first_day,
       COUNT(*) AS orders, SUM(amount) AS revenue
FROM orders WHERE status = 'completed' GROUP BY 1, 2 ORDER BY 2;
