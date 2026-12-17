## Hướng giải

1. Mẹo gaps & islands: trong một chuỗi ngày liên tiếp, `ngày − ROW_NUMBER()` không đổi; nó thay đổi sau mỗi khoảng trống.
2. GROUP BY theo khóa đó để có mỗi chuỗi một dòng (ngày bắt đầu, độ dài).
3. Chọn chuỗi dài nhất của mỗi người bằng ROW_NUMBER sắp theo độ dài giảm dần, ngày bắt đầu tăng dần.

## Query tham khảo

```sql
WITH g AS (
    SELECT player_id, login_day,
           login_day - (ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY login_day))::int AS grp
    FROM logins
), runs AS (
    SELECT player_id, MIN(login_day) AS run_start, COUNT(*) AS run_days
    FROM g
    GROUP BY player_id, grp
), best AS (
    SELECT player_id, run_start, run_days,
           ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY run_days DESC, run_start) AS rn,
           SUM(run_days) OVER (PARTITION BY player_id) AS active_days
    FROM runs
)
SELECT player_id, active_days, run_days AS longest_streak, run_start AS streak_start
FROM best
WHERE rn = 1
ORDER BY player_id;
```

## Lỗi thường gặp

- báo số ngày đăng nhập chứ không phải chuỗi dài nhất
- khi dài bằng nhau lại lấy chuỗi muộn nhất
- điều kiện `<= 2 ngày` gộp các chuỗi cách nhau một ngày trống

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
