## Hướng giải

1. Đưa `refunds` về một dòng mỗi đơn trước, nếu không phép join sẽ nhân dòng đơn hàng.
2. GMV cộng mọi đơn; đặt điều kiện `cancelled` trong `CASE`, không đặt ở `WHERE`.
3. `COALESCE` biến đơn không có hoàn tiền thành 0.

## Query tham khảo

```sql
WITH r AS (SELECT order_id, SUM(amount) AS refunded FROM refunds GROUP BY order_id)
SELECT o.channel, SUM(o.gross_amount) AS gmv,
       SUM(CASE WHEN o.status <> 'cancelled' THEN o.gross_amount - o.voucher - COALESCE(r.refunded, 0) ELSE 0 END) AS net_revenue,
       ROUND(SUM(CASE WHEN o.status <> 'cancelled' THEN o.gross_amount - o.voucher - COALESCE(r.refunded, 0) ELSE 0 END) * 100.0 / SUM(o.gross_amount), 2) AS net_to_gmv_pct
FROM orders o LEFT JOIN r ON r.order_id = o.order_id
GROUP BY o.channel ORDER BY gmv DESC, o.channel;
```

## Lỗi thường gặp

- join từng dòng refund nên đơn có hai lần hoàn bị cộng hai lần
- bỏ đơn hủy ra khỏi GMV

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
