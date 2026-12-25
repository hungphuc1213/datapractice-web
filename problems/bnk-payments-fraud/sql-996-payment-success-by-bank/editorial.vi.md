## Hướng giải

1. `COUNT(*) FILTER (WHERE …)` cho từng tử số.
2. Lần thử và đơn hàng là hai cấp khác nhau: dùng `COUNT(DISTINCT order_id)` cho cấp thứ hai.

## Query tham khảo

```sql
SELECT bank, COUNT(*) AS attempts, ROUND(COUNT(*) FILTER (WHERE status = 'success') * 100.0 / COUNT(*), 2) AS success_rate_pct,
       ROUND(COUNT(*) FILTER (WHERE failure_reason IN ('timeout', 'system_error')) * 100.0 / COUNT(*), 2) AS technical_fail_pct,
       ROUND(COUNT(DISTINCT order_id) FILTER (WHERE status = 'success') * 100.0 / COUNT(DISTINCT order_id), 2) AS order_success_pct
FROM payments GROUP BY bank ORDER BY success_rate_pct, bank;
```

## Lỗi thường gặp

- chia lỗi hệ thống cho số lần thất bại thay vì mọi lần thử
- tính lỗi của khách là lỗi hệ thống
- chia số đơn cho số lần thử

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
