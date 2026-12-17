## Hướng giải

1. `NTILE(n)` chia các dòng đã sắp thành n nhóm có số lượng (gần) bằng nhau.
2. Chiều của ORDER BY quyết định ai vào nhóm 1; thêm cột phụ để cách chia lặp lại được.

## Query tham khảo

```sql
WITH q AS (
    SELECT customer_id, spend_90d,
           NTILE(4) OVER (ORDER BY spend_90d DESC, customer_id) AS quartile
    FROM customers
)
SELECT customer_id, spend_90d, quartile,
       CASE quartile WHEN 1 THEN 'Gold' WHEN 2 THEN 'Silver' WHEN 3 THEN 'Bronze' ELSE 'Basic' END AS tier
FROM q
ORDER BY quartile, spend_90d DESC, customer_id;
```

## Lỗi thường gặp

- sắp tăng dần nên khách chi ít nhất thành Gold
- chia khoảng chi tiêu thành 4 đoạn bằng nhau thay vì 4 nhóm có số người bằng nhau
- tách đồng hạng theo customer_id giảm dần

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
