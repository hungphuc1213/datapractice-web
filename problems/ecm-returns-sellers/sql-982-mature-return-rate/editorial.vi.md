## Hướng giải

1. Chọn tập đơn trước: các đơn đã đóng cửa sổ trả hàng.
2. Đặt điều kiện 30 ngày trong `ON` để đơn không có lượt trả hợp lệ vẫn nằm trong mẫu số.
3. Dùng `COUNT(DISTINCT …)` ở cả hai vế.

## Query tham khảo

```sql
SELECT o.category, COUNT(DISTINCT o.order_id) AS delivered_orders, COUNT(DISTINCT r.order_id) AS returned_orders,
       ROUND(COUNT(DISTINCT r.order_id) * 100.0 / COUNT(DISTINCT o.order_id), 2) AS return_rate_pct
FROM orders o LEFT JOIN returns r ON r.order_id = o.order_id AND r.return_date <= o.delivered_date + 30
WHERE o.delivered_date <= DATE '2026-05-31' GROUP BY o.category ORDER BY return_rate_pct DESC, o.category;
```

## Lỗi thường gặp

- tính cả đơn giao trong tháng 6 khi cửa sổ trả hàng chưa đóng
- đếm kiện trả nên đơn trả làm hai kiện bị tính hai lần
- tính cả lượt trả sau ngày thứ 30

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
