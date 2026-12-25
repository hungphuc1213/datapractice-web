-- Expected verdict: WA
-- Bug: checks the quantity but not the date
-- Bug (vi): chỉ kiểm tra số lượng, bỏ qua ngày giao
WITH line_ok AS (
    SELECT l.order_id, COALESCE(SUM(s.qty_delivered), 0) >= l.qty_ordered AS ok
    FROM order_lines l LEFT JOIN shipments s ON s.order_id = l.order_id AND s.line_no = l.line_no GROUP BY l.order_id, l.line_no, l.qty_ordered),
order_ok AS (SELECT order_id, BOOL_AND(ok) AS ok FROM line_ok GROUP BY order_id)
SELECT o.region, COUNT(*) AS orders, COUNT(*) FILTER (WHERE k.ok) AS otif_orders, ROUND(COUNT(*) FILTER (WHERE k.ok) * 100.0 / COUNT(*), 2) AS otif_pct
FROM orders o JOIN order_ok k ON k.order_id = o.order_id GROUP BY o.region ORDER BY otif_pct, o.region;
