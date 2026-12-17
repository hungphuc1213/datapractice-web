## Hướng giải

1. Lọc đơn completed trong WHERE.
2. `DATE_TRUNC('month', ordered_at)` giữ năm và tháng, đưa ngày giờ về đầu tháng.
3. Ép về `::date`, GROUP BY đúng biểu thức đó rồi sắp xếp theo nó.

## Query tham khảo

```sql
SELECT
    DATE_TRUNC('month', ordered_at)::date AS month_start,
    COUNT(*)                              AS orders,
    SUM(amount)                           AS revenue
FROM orders
WHERE status = 'completed'
GROUP BY DATE_TRUNC('month', ordered_at)::date
ORDER BY month_start;
```

## Lỗi thường gặp

- tính cả đơn bị hủy
- gom theo EXTRACT(MONTH): kết quả chỉ là số tháng, và cùng tháng của hai năm sẽ bị gộp
- gom theo ngày thay vì theo tháng

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
