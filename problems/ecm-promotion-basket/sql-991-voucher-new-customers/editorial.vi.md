## Hướng giải

1. Xếp hạng **mọi** đơn của khách theo ngày, sau đó mới lọc voucher.
2. Điều kiện lọc phải đứng sau window function, nên dùng CTE.
3. Tiền giảm cho mọi người đều là cái giá để có khách mới.

## Query tham khảo

```sql
WITH o AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) AS n FROM orders )
SELECT voucher_code, COUNT(*) AS orders, COUNT(*) FILTER (WHERE n = 1) AS new_customers,
       ROUND(COUNT(*) FILTER (WHERE n = 1) * 100.0 / COUNT(*), 2) AS new_customer_pct,
       ROUND(SUM(discount) * 1.0 / NULLIF(COUNT(*) FILTER (WHERE n = 1), 0), 0) AS cost_per_new_customer
FROM o WHERE voucher_code IS NOT NULL GROUP BY voucher_code ORDER BY voucher_code;
```

## Lỗi thường gặp

- chỉ xếp hạng đơn có voucher nên khách cũ trông như khách mới
- dùng mã đơn thay cho ngày đặt
- bỏ qua tiền giảm cho khách cũ

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
