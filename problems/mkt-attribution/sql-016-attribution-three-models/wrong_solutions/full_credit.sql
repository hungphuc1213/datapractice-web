-- Expected verdict: WA
-- Bug: gives the full amount to every contact: the same sale is counted several times
-- Bug (vi): ghi đủ giá trị cho mọi lần tiếp xúc: cùng một đơn bị tính nhiều lần
WITH t AS (
    SELECT o.order_id, o.amount, COALESCE(p.channel, 'Direct') AS channel,
           ROW_NUMBER() OVER (PARTITION BY o.order_id ORDER BY p.touched_at DESC, p.touch_id DESC) AS from_last,
           ROW_NUMBER() OVER (PARTITION BY o.order_id ORDER BY p.touched_at, p.touch_id) AS from_first,
           COUNT(*) OVER (PARTITION BY o.order_id) AS n
    FROM orders o LEFT JOIN touchpoints p ON p.customer_id = o.customer_id AND p.touched_at <= o.ordered_at AND p.touched_at > o.ordered_at - INTERVAL '7 days'
)
SELECT channel, COALESCE(SUM(amount) FILTER (WHERE from_last = 1), 0) AS last_click, COALESCE(SUM(amount) FILTER (WHERE from_first = 1), 0) AS first_click,
       ROUND(SUM(amount * 1.0), 0) AS linear
FROM t GROUP BY channel ORDER BY channel;
