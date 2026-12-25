## Hướng giải

1. CTE đầu: tháng đầu tiên của mỗi khách.
2. CTE thứ hai: số khách khác nhau theo cohort và số tháng.
3. `FIRST_VALUE` trả về quy mô của tháng 0.

## Query tham khảo

```sql
WITH f AS (SELECT customer_id, DATE_TRUNC('month', MIN(order_date)) AS m0 FROM orders GROUP BY customer_id),
a AS (
    SELECT f.m0, (EXTRACT(YEAR FROM o.order_date) - EXTRACT(YEAR FROM f.m0)) * 12 + EXTRACT(MONTH FROM o.order_date) - EXTRACT(MONTH FROM f.m0) AS month_no,
           COUNT(DISTINCT o.customer_id) AS customers
    FROM orders o JOIN f ON f.customer_id = o.customer_id GROUP BY 1, 2
)
SELECT TO_CHAR(m0, 'YYYY-MM') AS cohort, month_no::int AS month_no, customers, ROUND(customers * 100.0 / FIRST_VALUE(customers) OVER (PARTITION BY m0 ORDER BY month_no), 1) AS retention_pct
FROM a ORDER BY cohort, month_no;
```

## Lỗi thường gặp

- đếm đơn: khách có hai đơn trông như hai khách quay lại
- chia cho tháng liền trước thay vì quy mô cohort

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
