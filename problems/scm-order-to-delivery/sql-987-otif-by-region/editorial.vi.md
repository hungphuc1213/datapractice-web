## Hướng giải

1. Đi lên từng grain một: chuyến giao, dòng hàng, đơn, khu vực.
2. Ở mức dòng, chỉ cộng số lượng giao đúng hạn; dùng `LEFT JOIN` để dòng chưa giao cho ra 0.
3. `BOOL_AND` trả lời câu hỏi "mọi dòng đều đạt?".

## Query tham khảo

```sql
WITH line_ok AS (
    SELECT l.order_id, COALESCE(SUM(s.qty_delivered) FILTER (WHERE s.delivered_date <= o.promised_date), 0) >= l.qty_ordered AS ok
    FROM order_lines l JOIN orders o ON o.order_id = l.order_id LEFT JOIN shipments s ON s.order_id = l.order_id AND s.line_no = l.line_no
    GROUP BY l.order_id, l.line_no, l.qty_ordered),
order_ok AS (SELECT order_id, BOOL_AND(ok) AS ok FROM line_ok GROUP BY order_id)
SELECT o.region, COUNT(*) AS orders, COUNT(*) FILTER (WHERE k.ok) AS otif_orders, ROUND(COUNT(*) FILTER (WHERE k.ok) * 100.0 / COUNT(*), 2) AS otif_pct
FROM orders o JOIN order_ok k ON k.order_id = o.order_id GROUP BY o.region ORDER BY otif_pct, o.region;
```

## Lỗi thường gặp

- inner join làm mất các dòng chưa từng được giao
- chấp nhận đơn ngay khi có một dòng đạt
- chỉ kiểm tra số lượng, bỏ qua ngày giao

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
