-- Expected verdict: WA
-- Bug: adds the cost once per application
-- Bug (vi): cộng chi phí theo từng hồ sơ
SELECT c.source, COUNT(a.application_id) AS applicants, COUNT(*) FILTER (WHERE a.interviewed = 'yes') AS interviewed,
       COUNT(*) FILTER (WHERE a.offer IN ('accepted', 'declined')) AS offers, COUNT(*) FILTER (WHERE a.offer = 'accepted') AS hires,
       ROUND(COUNT(*) FILTER (WHERE a.offer = 'accepted') * 100.0 / NULLIF(COUNT(*) FILTER (WHERE a.offer IN ('accepted', 'declined')), 0), 1) AS offer_acceptance_pct,
       ROUND(SUM(c.cost) * 1.0 / NULLIF(COUNT(*) FILTER (WHERE a.offer = 'accepted'), 0), 0) AS cost_per_hire
FROM source_costs c LEFT JOIN applications a ON a.source = c.source GROUP BY c.source ORDER BY c.source;
