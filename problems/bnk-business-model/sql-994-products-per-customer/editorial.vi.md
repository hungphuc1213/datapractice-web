## Hướng giải

1. Đếm theo từng khách trước, tính trung bình sau.
2. Bắt đầu từ `customers` bằng `LEFT JOIN`.
3. `COALESCE(n, 0)` giữ khách không có sản phẩm trong phép tính trung bình.

## Query tham khảo

```sql
WITH p AS (SELECT customer_id, COUNT(DISTINCT product) AS n FROM accounts WHERE status = 'active' GROUP BY customer_id)
SELECT c.segment, COUNT(*) AS customers, ROUND(AVG(COALESCE(p.n, 0)), 2) AS products_per_customer,
       ROUND(COUNT(*) FILTER (WHERE COALESCE(p.n, 0) >= 2) * 100.0 / COUNT(*), 2) AS multi_product_pct
FROM customers c LEFT JOIN p ON p.customer_id = c.customer_id GROUP BY c.segment ORDER BY c.segment;
```

## Lỗi thường gặp

- đếm số tài khoản thay cho số sản phẩm khác nhau
- làm mất khách không có sản phẩm nào đang hoạt động
- tính cả tài khoản đã đóng

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
