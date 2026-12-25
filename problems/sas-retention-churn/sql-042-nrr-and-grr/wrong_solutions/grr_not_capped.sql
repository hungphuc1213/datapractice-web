-- Expected verdict: WA
-- Bug: lets expansion hide the losses in GRR
-- Bug (vi): để phần mở rộng che mất phần mất đi trong GRR
WITH c AS (
    SELECT s.segment, s.account, s.mrr AS before, COALESCE(e.mrr, 0) AS after
    FROM account_mrr s LEFT JOIN account_mrr e ON e.account = s.account AND e.month = DATE '2026-06-01'
    WHERE s.month = DATE '2025-06-01'
)
SELECT segment, COUNT(*) AS accounts, ROUND(COUNT(*) FILTER (WHERE after > 0) * 100.0 / COUNT(*), 1) AS logo_retention_pct,
       ROUND(SUM(after) * 100.0 / SUM(before), 1) AS grr_pct, ROUND(SUM(after) * 100.0 / SUM(before), 1) AS nrr_pct
FROM c GROUP BY segment ORDER BY segment;
