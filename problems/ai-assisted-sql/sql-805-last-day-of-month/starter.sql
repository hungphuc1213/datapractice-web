-- Problem: sql-805-last-day-of-month
-- Tables: payments, report_period
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

SELECT p.method, COUNT(*) AS payments, SUM(p.amount) AS amount,
       ROUND(SUM(p.amount) * 100.0 / SUM(SUM(p.amount)) OVER (), 2) AS share
FROM payments p
CROSS JOIN report_period r
WHERE p.paid_at BETWEEN r.start_date AND r.end_date
GROUP BY p.method
ORDER BY amount DESC, p.method;
