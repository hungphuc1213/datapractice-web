-- Problem: sql-812-small-group-suppression
-- Tables: purchases, privacy_rules
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

SELECT p.city, COUNT(DISTINCT p.customer_id) AS customers,
       CASE WHEN COUNT(*) >= r.min_customers
            THEN ROUND(SUM(p.amount) * 1.0 / COUNT(DISTINCT p.customer_id), 2) END AS avg_spend,
       COUNT(*) < r.min_customers AS is_suppressed
FROM purchases p
CROSS JOIN privacy_rules r
GROUP BY p.city, r.min_customers
ORDER BY p.city;
