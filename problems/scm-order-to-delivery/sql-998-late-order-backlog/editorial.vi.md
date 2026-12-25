## Hướng giải

1. Tính số ngày trễ một lần trong CTE.
2. Kiểm tra ba nhóm cộng lại bằng `open_orders`.

## Query tham khảo

```sql
WITH o AS (SELECT hub, DATE '2026-06-30' - promised_date AS late FROM orders WHERE status = 'in_transit')
SELECT hub, COUNT(*) AS open_orders, COUNT(*) FILTER (WHERE late <= 0) AS not_late, COUNT(*) FILTER (WHERE late > 0 AND late <= 3) AS late_1_3,
       COUNT(*) FILTER (WHERE late > 3) AS late_over_3, ROUND(COUNT(*) FILTER (WHERE late > 0) * 100.0 / COUNT(*), 2) AS late_pct
FROM o GROUP BY hub ORDER BY late_pct DESC, hub;
```

## Lỗi thường gặp

- giữ đơn đã hủy trong danh sách đang mở
- làm mất đơn hẹn đúng hôm nay: các nhóm cộng lại không đủ

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
