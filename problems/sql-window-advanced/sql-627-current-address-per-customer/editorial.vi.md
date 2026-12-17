## Hướng giải

1. Đánh số các dòng của mỗi khách từ mới đến cũ bằng ROW_NUMBER; cột phụ làm thứ tự là duy nhất.
2. Giữ `rn = 1`. ROW_NUMBER không bao giờ lặp số, khác với RANK.
3. COUNT dạng window cho số lần đổi mà không cần query thứ hai.

## Query tham khảo

```sql
WITH r AS (
    SELECT customer_id, address, updated_at,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, change_id DESC) AS rn,
           COUNT(*)     OVER (PARTITION BY customer_id) AS changes
    FROM address_changes
)
SELECT customer_id, address, updated_at, changes
FROM r
WHERE rn = 1
ORDER BY customer_id;
```

## Lỗi thường gặp

- JOIN theo MAX(updated_at): đồng thời điểm trả hai dòng cho một khách
- RANK giữ mọi dòng đồng hạng 1
- khi đồng thời điểm lại lấy change_id nhỏ hơn

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
