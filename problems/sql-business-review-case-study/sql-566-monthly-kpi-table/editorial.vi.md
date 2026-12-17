## Hướng giải

1. Tổng hợp **riêng** từng nguồn về mức tháng (đơn hàng một CTE, đăng ký một CTE), rồi mới JOIN hai bảng tổng hợp.
2. JOIN bảng thô trước sẽ bị fan-out và nhân số đếm lên.
3. FILTER tách các chỉ số đơn hàng; LAG trên bảng tổng hợp cho mức thay đổi MoM.

## Query tham khảo

```sql
WITH m AS (
    SELECT DATE_TRUNC('month', order_date)::date                          AS month_start,
           COUNT(*)                                                       AS orders,
           COUNT(*) FILTER (WHERE status = 'delivered')                   AS delivered,
           SUM(amount) FILTER (WHERE status = 'delivered')                AS revenue,
           COUNT(DISTINCT customer_id) FILTER (WHERE status = 'delivered') AS buyers
    FROM orders
    GROUP BY 1
), s AS (
    SELECT DATE_TRUNC('month', signup_date)::date AS month_start, COUNT(*) AS new_signups
    FROM customers
    GROUP BY 1
)
SELECT m.month_start, m.orders, m.delivered, m.revenue,
       ROUND(m.revenue::numeric / NULLIF(m.delivered, 0), 0)                            AS aov,
       m.buyers,
       COALESCE(s.new_signups, 0)                                                        AS new_signups,
       ROUND((m.revenue - LAG(m.revenue) OVER (ORDER BY m.month_start)) * 100.0
             / LAG(m.revenue) OVER (ORDER BY m.month_start), 1)                          AS revenue_mom_pct
FROM m
LEFT JOIN s ON s.month_start = m.month_start
ORDER BY m.month_start;
```

## Lỗi thường gặp

- JOIN khách theo tháng đăng ký vào bảng đơn, nhân số đơn lên
- AOV chia cho mọi đơn, kể cả đơn hủy
- buyers đếm khách của mọi đơn

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
