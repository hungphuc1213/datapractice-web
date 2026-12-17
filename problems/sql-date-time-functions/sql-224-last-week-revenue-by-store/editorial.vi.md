## Hướng giải

1. TIMESTAMP so với DATE sẽ dùng 0 giờ của ngày đó: `'2026-03-14'` nghĩa là 2026-03-14 00:00:00.
2. Dùng khoảng nửa mở: `>=` mốc đầu, `<` ngày ngay sau mốc cuối. Cách này đúng với mọi phần giờ.
3. `DATE '2026-03-15' - INTERVAL '7 days'` = 2026-03-08 00:00:00.

## Query tham khảo

```sql
SELECT store, COUNT(*) AS orders, SUM(amount) AS revenue
FROM orders
WHERE status = 'completed'
  AND ordered_at >= DATE '2026-03-15' - INTERVAL '7 days'
  AND ordered_at <  DATE '2026-03-15'
GROUP BY store
ORDER BY revenue DESC, store;
```

## Lỗi thường gặp

- `BETWEEN '2026-03-08' AND '2026-03-14'` dừng ở 2026-03-14 00:00:00 nên mất đơn của ngày đó
- `<= '2026-03-15'` giữ cả đơn đúng 0 giờ ngày chạy báo cáo
- bắt đầu khoảng từ 2026-03-07

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
