## Hướng giải

1. Gộp `orders` về một dòng mỗi khách trước.
2. `LEFT JOIN` giữ lại khách không mua.
3. Chia cả doanh thu lẫn người mua cho tất cả khách.

## Query tham khảo

```sql
WITH b AS (SELECT visitor_id, SUM(amount) FILTER (WHERE refunded = 0) AS kept, COUNT(*) AS orders, SUM(refunded) AS refunds FROM orders GROUP BY visitor_id)
SELECT v.experiment, v.variant, COUNT(*) AS visitors, COUNT(b.visitor_id) AS buyers, ROUND(COUNT(b.visitor_id) * 100.0 / COUNT(*), 2) AS cvr_pct,
       ROUND(SUM(b.refunds) * 100.0 / NULLIF(SUM(b.orders), 0), 2) AS refund_rate_pct, ROUND(COALESCE(SUM(b.kept), 0) * 1.0 / COUNT(*), 0) AS kept_revenue_per_visitor
FROM visitors v LEFT JOIN b ON b.visitor_id = v.visitor_id GROUP BY v.experiment, v.variant ORDER BY v.experiment, v.variant;
```

## Lỗi thường gặp

- join thẳng bảng đơn: khách có hai đơn bị đếm hai lần
- bỏ khách không có đơn nên ai cũng chuyển đổi
- vẫn tính doanh thu của đơn đã hoàn tiền

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
