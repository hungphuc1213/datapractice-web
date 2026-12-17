## Hướng giải

1. Đếm người dùng khác nhau theo bước trong một CTE.
2. `LAG(users) OVER (ORDER BY step_no)` = bước trước; `FIRST_VALUE(users)` = bước 1.
3. Bảo vệ phép chia bằng NULLIF(…, 0) và nhân với 100.0.

## Query tham khảo

```sql
WITH steps(step_no, step) AS (
    VALUES (1, 'visit'), (2, 'view_product'), (3, 'add_to_cart'), (4, 'checkout'), (5, 'purchase')
), c AS (
            SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users
            FROM steps s LEFT JOIN events e ON e.event = s.step
            GROUP BY s.step_no, s.step
        )
        SELECT step_no, step, users,
               ROUND(users * 100.0 / NULLIF(LAG(users) OVER (ORDER BY step_no), 0), 1)   AS step_rate,
               ROUND(users * 100.0 / NULLIF(FIRST_VALUE(users) OVER (ORDER BY step_no), 0), 1) AS overall_rate
        FROM c
        ORDER BY step_no;
```

## Lỗi thường gặp

- step_rate chia cho bước 1 còn overall_rate chia cho bước trước
- tỉ lệ tính trên số sự kiện
- dùng LEAD (bước sau) thay vì LAG

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
