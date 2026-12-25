## Hướng giải

1. `generate_series(1, 6)` tạo số thứ tự tháng.
2. `CROSS JOIN` rồi đếm bằng `FILTER`.
3. SQL không có tích lũy kế: dùng `EXP(SUM(LN(x)) OVER (ORDER BY …))`.

## Query tham khảo

```sql
WITH m AS (SELECT generate_series(1, 6) AS month_no),
r AS (
    SELECT m.month_no, COUNT(*) FILTER (WHERE a.months_paid >= m.month_no) AS at_risk,
           COUNT(*) FILTER (WHERE a.months_paid = m.month_no AND a.status = 'churned') AS churned
    FROM m CROSS JOIN accounts a GROUP BY m.month_no
)
SELECT month_no, at_risk, churned, ROUND(churned * 100.0 / at_risk, 1) AS churn_pct,
       ROUND(EXP(SUM(LN(1 - churned * 1.0 / at_risk)) OVER (ORDER BY month_no)) * 100, 1) AS survival_pct
FROM r ORDER BY month_no;
```

## Lỗi thường gặp

- chia cho mọi tài khoản, kể cả tài khoản chưa đủ tuổi
- coi tài khoản đang hoạt động là đã rời đi khi lịch sử kết thúc

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
