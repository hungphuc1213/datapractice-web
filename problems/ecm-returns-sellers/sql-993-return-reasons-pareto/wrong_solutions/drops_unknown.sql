-- Expected verdict: WA
-- Bug: removes the returns without a reason, so every share is too high
-- Bug (vi): bỏ lượt trả không có lý do nên mọi tỷ trọng đều cao hơn thật
WITH r AS (SELECT reason AS reason, COUNT(*) AS returns, SUM(refund_amount) AS refunded FROM returns WHERE reason IS NOT NULL GROUP BY 1)
SELECT reason, returns, refunded, ROUND(refunded * 100.0 / SUM(refunded) OVER (), 2) AS share_pct,
       ROUND(SUM(refunded) OVER (ORDER BY refunded DESC, reason ROWS UNBOUNDED PRECEDING) * 100.0 / SUM(refunded) OVER (), 2) AS cumulative_pct
FROM r ORDER BY refunded DESC, reason;
