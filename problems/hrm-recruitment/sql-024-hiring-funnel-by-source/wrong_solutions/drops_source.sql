-- Expected verdict: WA
-- Bug: an inner join hides the source that cost money and brought nobody
-- Bug (vi): inner join che mất nguồn tốn tiền mà không có ai
SELECT c.source, COUNT(a.application_id) AS applicants, COUNT(*) FILTER (WHERE a.interviewed = 'yes') AS interviewed,
       COUNT(*) FILTER (WHERE a.offer IN ('accepted', 'declined')) AS offers, COUNT(*) FILTER (WHERE a.offer = 'accepted') AS hires,
       ROUND(COUNT(*) FILTER (WHERE a.offer = 'accepted') * 100.0 / NULLIF(COUNT(*) FILTER (WHERE a.offer IN ('accepted', 'declined')), 0), 1) AS offer_acceptance_pct,
       ROUND(MAX(c.cost) * 1.0 / NULLIF(COUNT(*) FILTER (WHERE a.offer = 'accepted'), 0), 0) AS cost_per_hire
FROM source_costs c JOIN applications a ON a.source = c.source GROUP BY c.source ORDER BY c.source;
