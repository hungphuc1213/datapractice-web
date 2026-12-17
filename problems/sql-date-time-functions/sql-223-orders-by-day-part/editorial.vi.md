## Hướng giải

1. `EXTRACT(HOUR FROM ordered_at)` trả về giờ 0-23, nên 13:59:59 đơn giản là giờ 13.
2. Đổi khoảng giờ thành nhãn bằng `CASE ... BETWEEN`; nhánh ELSE nhận các giờ còn lại.
3. GROUP BY biểu thức CASE (vị trí 1).

## Query tham khảo

```sql
SELECT
    CASE
        WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 6 AND 10  THEN 'Morning'
        WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 11 AND 13 THEN 'Lunch'
        WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 14 AND 17 THEN 'Afternoon'
        WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 18 AND 21 THEN 'Evening'
        ELSE 'Late'
    END          AS day_part,
    COUNT(*)     AS orders,
    SUM(amount)  AS revenue
FROM orders
WHERE status = 'completed'
GROUP BY 1;
```

## Lỗi thường gặp

- so sánh giờ với `< '13:59'`: 13:59:59 rơi vào Afternoon
- Lunch là 11-14 nên 14:00:00 bị tính vào Lunch
- lấy MINUTE thay vì HOUR

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
