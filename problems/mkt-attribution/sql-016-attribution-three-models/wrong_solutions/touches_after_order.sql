-- Expected verdict: WA
-- Bug: also counts contacts after the purchase, which cannot have caused it
-- Bug (vi): tính cả lần tiếp xúc sau khi mua, vốn không thể tạo ra đơn
WITH t AS (
    SELECT o.order_id, o.amount, COALESCE(p.channel, 'Direct') AS channel,
           ROW_NUMBER() OVER (PARTITION BY o.order_id ORDER BY p.touched_at DESC, p.touch_id DESC) AS from_last,
           ROW_NUMBER() OVER (PARTITION BY o.order_id ORDER BY p.touched_at, p.touch_id) AS from_first,
           COUNT(*) OVER (PARTITION BY o.order_id) AS n
    FROM orders o LEFT JOIN touchpoints p ON p.customer_id = o.customer_id AND p.touched_at > o.ordered_at - INTERVAL '7 days'
)
SELECT channel, COALESCE(SUM(amount) FILTER (WHERE from_last = 1), 0) AS last_click, COALESCE(SUM(amount) FILTER (WHERE from_first = 1), 0) AS first_click,
       ROUND(SUM(amount * 1.0 / n), 0) AS linear
FROM t GROUP BY channel ORDER BY channel;
