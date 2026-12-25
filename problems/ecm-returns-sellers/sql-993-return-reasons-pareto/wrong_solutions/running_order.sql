-- Expected verdict: WA
-- Bug: accumulates in alphabetical order
-- Bug (vi): cộng dồn theo thứ tự bảng chữ cái
WITH r AS (SELECT COALESCE(reason, 'Unknown') AS reason, COUNT(*) AS returns, SUM(refund_amount) AS refunded FROM returns  GROUP BY 1)
SELECT reason, returns, refunded, ROUND(refunded * 100.0 / SUM(refunded) OVER (), 2) AS share_pct,
       ROUND(SUM(refunded) OVER (ORDER BY 1, reason ROWS UNBOUNDED PRECEDING) * 100.0 / SUM(refunded) OVER (), 2) AS cumulative_pct
FROM r ORDER BY refunded DESC, reason;
