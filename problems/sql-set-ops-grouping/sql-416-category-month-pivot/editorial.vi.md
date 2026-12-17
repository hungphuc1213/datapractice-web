## Hướng giải

1. Pivot trong SQL = mỗi cột kết quả là một hàm tổng hợp với FILTER riêng (hoặc `SUM(CASE WHEN … THEN amount END)`).
2. Bọc mỗi cột bằng COALESCE(…, 0) vì FILTER rỗng trả về NULL.

## Query tham khảo

```sql
SELECT
    category,
    COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 1), 0) AS jan,
    COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 2), 0) AS feb,
    COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 3), 0) AS mar,
    SUM(amount)                                                               AS q1_total
FROM sales
WHERE NOT returned
  AND sale_date >= DATE '2026-01-01' AND sale_date < DATE '2026-04-01'
GROUP BY category
ORDER BY category;
```

## Lỗi thường gặp

- để NULL cho tháng không có doanh số
- đếm số giao dịch thay vì cộng amount
- giữ giao dịch bị trả

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
