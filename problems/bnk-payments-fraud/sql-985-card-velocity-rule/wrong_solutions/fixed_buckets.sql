-- Expected verdict: WA
-- Bug: uses fixed 10-minute blocks, so an attack across two blocks escapes
-- Bug (vi): dùng khung 10 phút cố định nên đợt tấn công vắt qua hai khung bị lọt
WITH w AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY card_id, FLOOR(EXTRACT(EPOCH FROM paid_at) / 600) ORDER BY paid_at) AS n FROM card_payments)
SELECT card_id, COUNT(*) AS flagged_payments, MIN(paid_at) AS first_flagged_at, SUM(amount) AS flagged_amount FROM w WHERE n >= 4 GROUP BY card_id ORDER BY flagged_payments DESC, card_id;
