-- Expected verdict: WA
-- Bug: joins the payments without adding them up: an invoice paid in two parts is counted twice
-- Bug (vi): nối thẳng các lần trả mà không cộng trước: hóa đơn trả hai lần bị tính hai lần
WITH p AS (SELECT invoice_id, amount AS paid FROM payments),
o AS (
    SELECT i.payer, DATE '2026-06-30' - i.sent_on AS age, i.amount - COALESCE(p.paid, 0) AS open_amount
    FROM invoices i LEFT JOIN p ON p.invoice_id = i.invoice_id
)
SELECT payer, SUM(open_amount) AS open_amount, COALESCE(SUM(open_amount) FILTER (WHERE age <= 30), 0) AS days_0_30, COALESCE(SUM(open_amount) FILTER (WHERE age BETWEEN 31 AND 60), 0) AS days_31_60,
       COALESCE(SUM(open_amount) FILTER (WHERE age BETWEEN 61 AND 90), 0) AS days_61_90, COALESCE(SUM(open_amount) FILTER (WHERE age > 90), 0) AS days_over_90,
       ROUND(COALESCE(SUM(open_amount) FILTER (WHERE age > 90), 0) * 100.0 / SUM(open_amount), 1) AS over_90_pct
FROM o WHERE open_amount > 0 GROUP BY payer ORDER BY payer;
