## Hướng giải

1. Ép `ordered_at::date` để các giờ trong cùng một ngày thành một giá trị.
2. `cuối - đầu + 1` tính cả hai đầu; `COUNT(DISTINCT ngày)` đếm số ngày hoạt động.
3. Ép một vế về numeric trước khi chia để giữ phần thập phân.

## Query tham khảo

```sql
SELECT
    store,
    MIN(ordered_at::date)                                       AS first_day,
    MAX(ordered_at::date)                                       AS last_day,
    MAX(ordered_at::date) - MIN(ordered_at::date) + 1           AS span_days,
    COUNT(DISTINCT ordered_at::date)                            AS active_days,
    ROUND(COUNT(*)::numeric / COUNT(DISTINCT ordered_at::date), 2) AS orders_per_active_day
FROM orders
WHERE status = 'completed'
GROUP BY store
ORDER BY store;
```

## Lỗi thường gặp

- span_days quên tính ngày đầu (+1)
- đếm timestamp khác nhau thay vì ngày khác nhau
- chia số nguyên làm mất phần thập phân của orders_per_active_day

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
