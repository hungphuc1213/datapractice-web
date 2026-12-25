## Hướng giải

1. Lọc trước, rồi gộp mỗi khách một dòng.
2. Trong PostgreSQL, ngày − ngày ra số ngày.
3. Thứ tự các nhánh `CASE` rất quan trọng.

## Query tham khảo

```sql
WITH r AS (
    SELECT customer_id, DATE '2026-06-30' - MAX(order_date) AS recency_days, COUNT(*) AS frequency, SUM(amount) AS monetary
    FROM orders WHERE status = 'completed' AND order_date <= DATE '2026-06-30' GROUP BY customer_id
)
SELECT customer_id, recency_days, frequency, monetary,
       CASE WHEN recency_days <= 90 AND frequency >= 5 THEN 'Champion' WHEN recency_days <= 90 THEN 'Active' WHEN frequency >= 5 THEN 'At risk' ELSE 'Lost' END AS segment
FROM r ORDER BY customer_id;
```

## Lỗi thường gặp

- tính cả đơn hủy: khách đã mất trông như còn hoạt động
- lấy cả đơn sau ngày chốt nên recency bị âm
- dùng < 90 nên chuyển nhầm khách đúng 90 ngày

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
