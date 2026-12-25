-- Expected verdict: WA
-- Bug: lists only predicted labels, so the label the model always misses is hidden
-- Bug (vi): chỉ liệt kê nhãn được dự đoán nên giấu mất nhãn mà mô hình luôn bỏ sót
WITH c AS (
    SELECT l.label,
           COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label = l.label) AS tp,
           COUNT(*) FILTER (WHERE g.human_label <> l.label AND g.ai_label = l.label) AS fp,
           COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label <> l.label) AS fn
    FROM (SELECT DISTINCT ai_label AS label FROM golden_set) l
    CROSS JOIN golden_set g
    GROUP BY l.label
)
SELECT label, tp, fp, fn,
       ROUND(tp * 100.0 / NULLIF(tp + fp, 0), 2) AS precision,
       ROUND(tp * 100.0 / NULLIF(tp + fn, 0), 2) AS recall
FROM c
ORDER BY label;
