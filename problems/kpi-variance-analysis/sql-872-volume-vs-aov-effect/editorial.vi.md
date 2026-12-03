## Hướng giải

1. Số đơn, doanh thu và AOV theo tháng trong một CTE.
2. LAG đưa tháng trước lên cùng dòng.
3. Doanh thu = số đơn × AOV, nên ΔDoanh thu = ΔSố đơn × AOV_trước + ΔAOV × Số đơn_nay, cộng vừa khít.

## Query tham khảo

```sql
WITH m AS (
    SELECT DATE_TRUNC('month', order_date)::date AS month, COUNT(*) AS orders, SUM(amount) AS revenue,
           SUM(amount)::numeric / COUNT(*) AS aov
    FROM orders
    WHERE status = 'completed'
    GROUP BY 1
),
w AS (
    SELECT *, LAG(orders) OVER (ORDER BY month) AS p_orders, LAG(revenue) OVER (ORDER BY month) AS p_revenue,
           LAG(aov) OVER (ORDER BY month) AS p_aov
    FROM m
)
SELECT month, orders, revenue, revenue - p_revenue AS revenue_change,
       ROUND((orders - p_orders) * p_aov, 0) AS volume_effect,
       ROUND((aov - p_aov) * orders, 0) AS aov_effect
FROM w
WHERE p_orders IS NOT NULL
ORDER BY month;
```

## Lỗi thường gặp

- hiệu ứng AOV nhân với số đơn tháng trước (hai hiệu ứng không còn cộng đúng)
- tính cả đơn bị hủy

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
