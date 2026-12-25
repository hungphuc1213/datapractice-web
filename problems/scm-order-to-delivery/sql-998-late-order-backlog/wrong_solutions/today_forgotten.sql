-- Expected verdict: WA
-- Bug: loses the orders promised for today: the buckets do not add up
-- Bug (vi): làm mất đơn hẹn đúng hôm nay: các nhóm cộng lại không đủ
WITH o AS (SELECT hub, DATE '2026-06-30' - promised_date AS late FROM orders WHERE status = 'in_transit')
SELECT hub, COUNT(*) AS open_orders, COUNT(*) FILTER (WHERE late < 0) AS not_late, COUNT(*) FILTER (WHERE late > 0 AND late <= 3) AS late_1_3,
       COUNT(*) FILTER (WHERE late > 3) AS late_over_3, ROUND(COUNT(*) FILTER (WHERE late > 0) * 100.0 / COUNT(*), 2) AS late_pct
FROM o GROUP BY hub ORDER BY late_pct DESC, hub;
