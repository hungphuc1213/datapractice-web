## Hướng giải

1. Chuyển ba chiều thành các dòng (dimension, value) bằng UNION ALL.
2. Cộng từng tuần bằng FILTER, rồi trừ cho nhau.
3. Sắp theo mức thay đổi tuyệt đối: giảm % lớn ở nhóm nhỏ ít quan trọng hơn giảm vừa phải ở nhóm lớn.

## Query tham khảo

```sql
WITH unpivoted AS (
    SELECT week, 'region' AS dimension, region AS value, revenue FROM weekly_sales
    UNION ALL SELECT week, 'channel', channel, revenue FROM weekly_sales
    UNION ALL SELECT week, 'category', category, revenue FROM weekly_sales
),
agg AS (
    SELECT dimension, value,
           SUM(revenue) FILTER (WHERE week = (SELECT MIN(week) FROM weekly_sales)) AS prev_week,
           SUM(revenue) FILTER (WHERE week = (SELECT MAX(week) FROM weekly_sales)) AS curr_week
    FROM unpivoted
    GROUP BY dimension, value
)
SELECT dimension, value, prev_week, curr_week, curr_week - prev_week AS change,
       ROUND((curr_week - prev_week) * 100.0 / prev_week, 2) AS change_pct
FROM agg
ORDER BY change, dimension, value
LIMIT 3;
```

## Lỗi thường gặp

- xếp hạng theo % thay đổi thay vì số tiền thay đổi
- chỉ xem chiều region

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
