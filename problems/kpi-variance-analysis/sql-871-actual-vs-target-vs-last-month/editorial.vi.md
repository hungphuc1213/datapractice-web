## Hướng giải

1. Tính doanh thu tháng trước bằng LAG phân vùng theo region **trước khi** lọc tháng gần nhất (WHERE chạy trước window function).
2. Ghép target theo tháng và vùng.
3. Chênh lệch % luôn chia cho giá trị tham chiếu (target, tháng trước).

## Query tham khảo

```sql
WITH r AS (
    SELECT month, region, revenue,
           LAG(revenue) OVER (PARTITION BY region ORDER BY month) AS last_month
    FROM monthly_revenue
)
SELECT r.region, r.revenue, t.target,
       ROUND((r.revenue - t.target) * 100.0 / t.target, 2) AS vs_target_pct,
       ROUND((r.revenue - r.last_month) * 100.0 / r.last_month, 2) AS vs_last_month_pct
FROM r
JOIN targets t ON t.month = r.month AND t.region = r.region
WHERE r.month = (SELECT MAX(month) FROM monthly_revenue)
ORDER BY vs_target_pct DESC, r.region;
```

## Lỗi thường gặp

- LAG thiếu PARTITION BY region nên so với vùng khác
- chia chênh lệch cho doanh thu thay vì target

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
