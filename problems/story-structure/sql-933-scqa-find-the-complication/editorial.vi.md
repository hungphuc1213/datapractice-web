## Hướng giải

1. LAG(revenue) OVER (PARTITION BY region ORDER BY month_start) đưa tháng trước lên cùng dòng.
2. Lọc tháng gần nhất **sau** window function, nếu không LAG sẽ không có dòng trước để đọc.
3. Sắp CASE từ điều kiện cụ thể nhất đến chung nhất.

## Query tham khảo

```sql
WITH k AS (
    SELECT month_start, region, revenue, target,
           LAG(revenue) OVER (PARTITION BY region ORDER BY month_start) AS prev_revenue
    FROM monthly_kpi
)
SELECT region,
       ROUND(revenue * 100.0 / target, 2) AS attainment,
       ROUND((revenue - prev_revenue) * 100.0 / prev_revenue, 2) AS mom_change,
       CASE WHEN revenue * 100.0 / target < 95 AND revenue < prev_revenue THEN 'complication'
            WHEN revenue * 100.0 / target < 95 THEN 'watch'
            ELSE 'on track' END AS verdict
FROM k
WHERE month_start = (SELECT MAX(month_start) FROM monthly_kpi)
ORDER BY attainment, region;
```

## Lỗi thường gặp

- so với tháng đầu tiên của dữ liệu thay vì tháng liền trước
- dùng <= 95 thay vì < 95

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
