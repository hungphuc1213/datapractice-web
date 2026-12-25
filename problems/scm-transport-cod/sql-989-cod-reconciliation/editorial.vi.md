## Hướng giải

1. Cộng tiền chuyển theo đơn trước khi join.
2. `LEFT JOIN` từ deliveries để giữ đơn chưa nộp.
3. Đơn còn mở khi đã nộp < phải nộp, chưa có lần chuyển nào thì tính là 0.

## Query tham khảo

```sql
WITH r AS (SELECT order_id, SUM(amount) AS paid FROM remittances GROUP BY order_id)
SELECT d.carrier, SUM(d.cod_amount) AS cod_due, SUM(COALESCE(r.paid, 0)) AS cod_received, SUM(d.cod_amount - COALESCE(r.paid, 0)) AS outstanding,
       COUNT(*) FILTER (WHERE COALESCE(r.paid, 0) < d.cod_amount) AS open_orders
FROM deliveries d LEFT JOIN r ON r.order_id = d.order_id WHERE d.status = 'delivered' GROUP BY d.carrier ORDER BY outstanding DESC, d.carrier;
```

## Lỗi thường gặp

- join từng lần chuyển: đơn trả hai lần bị tính nợ gấp đôi
- làm mất đơn chưa nộp đồng nào, đúng vấn đề cần tìm
- đòi tiền cả đơn đã hoàn về

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
