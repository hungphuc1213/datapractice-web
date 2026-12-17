## Hướng giải

1. Pivot sự kiện thành mỗi người một dòng với thời điểm đầu tiên của từng bước (`MIN(...) FILTER`).
2. So sánh với NULL không bao giờ đúng, nên người chưa tới bước đó tự bị loại.
3. Nối chuỗi điều kiện: carted phải thỏa cả điều kiện của viewed.

## Query tham khảo

```sql
WITH f AS (
    SELECT user_id,
           MIN(event_time) FILTER (WHERE event = 'visit')        AS t1,
           MIN(event_time) FILTER (WHERE event = 'view_product') AS t2,
           MIN(event_time) FILTER (WHERE event = 'add_to_cart')  AS t3
    FROM events
    GROUP BY user_id
)
        SELECT
            COUNT(t1)                                                    AS visited,
            COUNT(*) FILTER (WHERE t2 >= t1)                             AS viewed,
            COUNT(*) FILTER (WHERE t2 >= t1 AND t3 >= t2)                AS carted
        FROM f;
```

## Lỗi thường gặp

- đếm mọi người có sự kiện, bỏ qua thứ tự
- so thời điểm thêm giỏ với visit thay vì với lượt xem
- dùng thời điểm cuối cùng của mỗi sự kiện (MAX)

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
