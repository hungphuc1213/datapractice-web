-- Expected verdict: WA
-- Bug: joins items and payments directly, so each multiplies the other (fan-out)
-- Bug (vi): join trực tiếp items với payments nên hai bảng nhân dòng lẫn nhau (fan-out)
SELECT o.channel, COUNT(DISTINCT o.order_id) AS orders,
       SUM(i.quantity * i.unit_price) AS ordered_value,
       SUM(p.amount) AS paid_amount
FROM orders o
LEFT JOIN order_items i ON i.order_id = o.order_id
LEFT JOIN payments p ON p.order_id = o.order_id
GROUP BY o.channel
ORDER BY ordered_value DESC, o.channel;
