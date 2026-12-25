-- Expected verdict: WA
-- Bug: divides the whole MRR of 2026 by that of 2025, new customers included
-- Bug (vi): lấy toàn bộ MRR 2026 chia cho MRR 2025, gồm cả khách mới
WITH b AS (SELECT segment, COUNT(*) AS n, SUM(mrr) AS v FROM account_mrr WHERE month = DATE '2025-06-01' GROUP BY segment),
e AS (SELECT segment, SUM(mrr) AS v FROM account_mrr WHERE month = DATE '2026-06-01' GROUP BY segment),
c AS (SELECT s.segment, s.mrr AS before, COALESCE(x.mrr, 0) AS after FROM account_mrr s LEFT JOIN account_mrr x ON x.account = s.account AND x.month = DATE '2026-06-01' WHERE s.month = DATE '2025-06-01')
SELECT c.segment, COUNT(*) AS accounts, ROUND(COUNT(*) FILTER (WHERE after > 0) * 100.0 / COUNT(*), 1) AS logo_retention_pct,
       ROUND(SUM(LEAST(after, before)) * 100.0 / SUM(before), 1) AS grr_pct, ROUND(MAX(e.v) * 100.0 / MAX(b.v), 1) AS nrr_pct
FROM c JOIN b ON b.segment = c.segment JOIN e ON e.segment = c.segment GROUP BY c.segment ORDER BY c.segment;
