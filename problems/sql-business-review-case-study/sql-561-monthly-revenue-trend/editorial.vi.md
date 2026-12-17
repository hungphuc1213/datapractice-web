## Hướng giải

1. Gom về mỗi tháng một dòng trong CTE.
2. `LAG(revenue)` cho tháng trước để tính MoM.
3. Lũy kế bằng `SUM() OVER (PARTITION BY năm ORDER BY tháng)` bắt đầu lại mỗi năm.

## Query tham khảo

```sql
WITH m AS (
    SELECT DATE_TRUNC('month', order_date)::date AS month_start, SUM(amount) AS revenue
    FROM orders
    WHERE status = 'delivered'
    GROUP BY 1
)
SELECT
    month_start,
    revenue,
    ROUND((revenue - LAG(revenue) OVER (ORDER BY month_start)) * 100.0
          / LAG(revenue) OVER (ORDER BY month_start), 1)                           AS mom_pct,
    SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month_start) ORDER BY month_start) AS ytd_revenue
FROM m
ORDER BY month_start;
```

## Lỗi thường gặp

- lũy kế không bắt đầu lại vào tháng 1
- chia mức thay đổi cho tháng hiện tại
- tính cả đơn hủy và đơn trả vào doanh thu

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
