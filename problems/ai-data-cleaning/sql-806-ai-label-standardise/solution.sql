SELECT COALESCE(m.clean_label, 'Needs review') AS label, COUNT(*) AS tickets,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS share
FROM tickets t
LEFT JOIN label_map m ON m.raw_label = LOWER(TRIM(t.ai_label))
GROUP BY COALESCE(m.clean_label, 'Needs review')
ORDER BY tickets DESC, label;
