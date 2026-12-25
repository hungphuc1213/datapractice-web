-- Expected verdict: WA
-- Bug: forgets partly paid invoices
-- Bug (vi): bỏ quên hóa đơn mới trả một phần
WITH p AS (SELECT invoice_id, SUM(amount) AS paid FROM payments GROUP BY invoice_id),
o AS (
    SELECT i.payer, DATE '2026-06-30' - i.sent_on AS age, i.amount - COALESCE(p.paid, 0) AS open_amount
    FROM invoices i LEFT JOIN p ON p.invoice_id = i.invoice_id
)
SELECT payer, SUM(open_amount) AS open_amount, COALESCE(SUM(open_amount) FILTER (WHERE age <= 30), 0) AS days_0_30, COALESCE(SUM(open_amount) FILTER (WHERE age BETWEEN 31 AND 60), 0) AS days_31_60,
       COALESCE(SUM(open_amount) FILTER (WHERE age BETWEEN 61 AND 90), 0) AS days_61_90, COALESCE(SUM(open_amount) FILTER (WHERE age > 90), 0) AS days_over_90,
       ROUND(COALESCE(SUM(open_amount) FILTER (WHERE age > 90), 0) * 100.0 / SUM(open_amount), 1) AS over_90_pct
FROM o WHERE open_amount > 0 AND open_amount NOT IN (SELECT i.amount - p.paid FROM invoices i JOIN p ON p.invoice_id = i.invoice_id) GROUP BY payer ORDER BY payer;
