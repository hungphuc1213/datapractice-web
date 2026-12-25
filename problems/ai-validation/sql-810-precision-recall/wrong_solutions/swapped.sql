-- Expected verdict: WA
-- Bug: swaps precision and recall
-- Bug (vi): đảo precision và recall
WITH l AS (SELECT human_label AS label FROM golden_set UNION SELECT ai_label FROM golden_set),
     c AS (SELECT l.label, COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label = l.label) AS tp, COUNT(*) FILTER (WHERE g.human_label <> l.label AND g.ai_label = l.label) AS fp,
                  COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label <> l.label) AS fn FROM l CROSS JOIN golden_set g GROUP BY l.label)
SELECT label, tp, fp, fn, ROUND(tp * 100.0 / NULLIF(tp + fn, 0), 2) AS precision, ROUND(tp * 100.0 / NULLIF(tp + fp, 0), 2) AS recall FROM c ORDER BY label;
