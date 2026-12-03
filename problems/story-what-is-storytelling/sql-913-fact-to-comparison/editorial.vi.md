## Hướng giải

1. Xoay hai tuần bằng SUM(...) FILTER, dùng MIN / MAX của week_start để phân biệt.
2. Tính mức thay đổi so với tuần trước (mốc so sánh), nhân 100.0 để tránh chia số nguyên.

## Query tham khảo

```sql
WITH w AS (
    SELECT store,
           SUM(revenue) FILTER (WHERE week_start = (SELECT MAX(week_start) FROM store_weekly)) AS this_week,
           SUM(revenue) FILTER (WHERE week_start = (SELECT MIN(week_start) FROM store_weekly)) AS last_week
    FROM store_weekly
    GROUP BY store
)
SELECT store, this_week, last_week, ROUND((this_week - last_week) * 100.0 / last_week, 2) AS change_pct
FROM w
ORDER BY change_pct DESC, store;
```

## Lỗi thường gặp

- chia mức thay đổi cho tuần này thay vì tuần trước
- sắp xếp theo doanh thu tuần này thay vì mức thay đổi

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
