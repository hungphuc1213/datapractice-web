-- Expected verdict: WA
-- Bug: treats every unpaid claim as denied
-- Bug (vi): coi mọi hồ sơ chưa trả là bị từ chối
SELECT insurer, COUNT(*) FILTER (WHERE status <> 'pending') AS decided, COUNT(*) FILTER (WHERE status <> 'paid') AS denied,
       ROUND(COUNT(*) FILTER (WHERE status = 'denied') * 100.0 / COUNT(*) FILTER (WHERE status <> 'pending'), 1) AS denial_pct,
       ROUND(COALESCE(SUM(amount) FILTER (WHERE status = 'denied'), 0) * 100.0 / SUM(amount) FILTER (WHERE status <> 'pending'), 1) AS denied_value_pct,
       COALESCE(SUM(amount) FILTER (WHERE status = 'pending'), 0) AS pending_amount
FROM claims GROUP BY insurer ORDER BY insurer;
