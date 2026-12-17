## Hướng giải

1. Một danh sách bước kèm thứ tự (`VALUES` trong CTE) cố định thứ tự phễu và bảo đảm mỗi bước có một dòng.
2. LEFT JOIN events rồi đếm `DISTINCT user_id`; COUNT một cột cho 0 với bước không có sự kiện.

## Query tham khảo

```sql
WITH steps(step_no, step) AS (
    VALUES (1, 'visit'), (2, 'view_product'), (3, 'add_to_cart'), (4, 'checkout'), (5, 'purchase')
)
        SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users
        FROM steps s
        LEFT JOIN events e ON e.event = s.step
        GROUP BY s.step_no, s.step
        ORDER BY s.step_no;
```

## Lỗi thường gặp

- COUNT(*) đếm sự kiện nên sự kiện lặp làm phình bước
- sắp các bước theo bảng chữ cái
- chỉ GROUP BY bảng events: không có step_no và không có dòng cho bước chưa ai đạt

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
