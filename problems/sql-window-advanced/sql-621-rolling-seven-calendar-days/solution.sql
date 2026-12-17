SELECT
    kitchen, day, boxes,
    SUM(boxes) OVER (
        PARTITION BY kitchen
        ORDER BY day
        RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW
    ) AS boxes_7d
FROM daily_boxes
ORDER BY kitchen, day;
