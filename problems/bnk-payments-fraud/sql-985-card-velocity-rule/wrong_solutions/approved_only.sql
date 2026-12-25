-- Expected verdict: WA
-- Bug: ignores the declined attempts
-- Bug (vi): bỏ qua các lần thử bị từ chối
WITH w AS (SELECT *, COUNT(*) OVER (PARTITION BY card_id ORDER BY paid_at RANGE BETWEEN INTERVAL '10 minutes' PRECEDING AND CURRENT ROW) AS n FROM card_payments WHERE status = 'approved')
SELECT card_id, COUNT(*) AS flagged_payments, MIN(paid_at) AS first_flagged_at, SUM(amount) AS flagged_amount
FROM w WHERE n >= 4 GROUP BY card_id ORDER BY flagged_payments DESC, card_id;
