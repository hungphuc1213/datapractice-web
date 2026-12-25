## Hướng giải

1. Hai bước: đếm người dùng theo ngày, rồi lấy trung bình cả tháng.
2. Lấy tổng chia 30. `AVG` chỉ nhìn thấy những ngày có dòng.

## Query tham khảo

```sql
WITH d AS (SELECT plan, activity_date, COUNT(DISTINCT user_id) AS dau FROM activity GROUP BY plan, activity_date),
m AS (SELECT plan, COUNT(DISTINCT user_id) AS mau FROM activity GROUP BY plan)
SELECT m.plan, m.mau, ROUND(SUM(d.dau) / 30.0, 2) AS avg_dau, ROUND(SUM(d.dau) / 30.0 / m.mau * 100, 1) AS stickiness_pct
FROM m JOIN d ON d.plan = m.plan GROUP BY m.plan, m.mau ORDER BY stickiness_pct DESC, m.plan;
```

## Lỗi thường gặp

- đếm dòng thay vì người dùng: một người dùng nhiều trông như ba người
- chỉ lấy trung bình những ngày có hoạt động: cuối tuần biến mất

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
