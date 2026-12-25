-- Expected verdict: WA
-- Bug: INNER JOIN drops every ticket whose label is not in the map
-- Bug (vi): INNER JOIN làm mất mọi ticket có nhãn không nằm trong bảng map
SELECT m.clean_label AS label, COUNT(*) AS tickets,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS share
FROM tickets t
JOIN label_map m ON m.raw_label = LOWER(TRIM(t.ai_label))
GROUP BY m.clean_label
ORDER BY tickets DESC, label;
