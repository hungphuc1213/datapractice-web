## Hướng giải

1. Giữ đơn delivered; gắn tháng đầu tiên của mỗi khách bằng `MIN(...) OVER (PARTITION BY customer_id)`.
2. Một dòng là khách mới khi tháng của nó bằng tháng đầu tiên, là quay lại khi muộn hơn.
3. Tách số khách và doanh thu bằng FILTER; COALESCE tổng rỗng về 0.

## Query tham khảo

```sql
WITH d AS (
    SELECT customer_id, amount,
           DATE_TRUNC('month', order_date)::date AS month_start,
           MIN(DATE_TRUNC('month', order_date)::date) OVER (PARTITION BY customer_id) AS first_month
    FROM orders
    WHERE status = 'delivered'
)
SELECT
    month_start,
    COUNT(DISTINCT customer_id) FILTER (WHERE month_start = first_month) AS new_customers,
    COUNT(DISTINCT customer_id) FILTER (WHERE month_start > first_month) AS returning_customers,
    COALESCE(SUM(amount) FILTER (WHERE month_start = first_month), 0)   AS new_revenue,
    COALESCE(SUM(amount) FILTER (WHERE month_start > first_month), 0)   AS returning_revenue
FROM d
GROUP BY month_start
ORDER BY month_start;
```

## Lỗi thường gặp

- tháng đầu tiên tính cả đơn bị hủy
- chỉ đơn đầu tiên là 'mới': đơn thứ hai trong tháng đầu bị tính là quay lại
- dùng tháng đăng ký thay vì tháng có đơn đầu tiên

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
