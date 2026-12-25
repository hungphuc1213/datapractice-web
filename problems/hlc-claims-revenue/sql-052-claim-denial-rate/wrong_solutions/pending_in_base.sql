-- Expected verdict: WA
-- Bug: divides by all claims: the rate drops whenever many new claims are sent
-- Bug (vi): chia cho mọi hồ sơ: cứ gửi nhiều hồ sơ mới là tỷ lệ giảm
SELECT insurer, COUNT(*) FILTER (WHERE status <> 'pending') AS decided, COUNT(*) FILTER (WHERE status = 'denied') AS denied,
       ROUND(COUNT(*) FILTER (WHERE status = 'denied') * 100.0 / COUNT(*), 1) AS denial_pct,
       ROUND(COALESCE(SUM(amount) FILTER (WHERE status = 'denied'), 0) * 100.0 / SUM(amount) FILTER (WHERE status <> 'pending'), 1) AS denied_value_pct,
       COALESCE(SUM(amount) FILTER (WHERE status = 'pending'), 0) AS pending_amount
FROM claims GROUP BY insurer ORDER BY insurer;
