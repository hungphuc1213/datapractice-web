## Hướng giải

1. Neo hai cửa sổ vào MAX(report_date) từ một CTE một dòng; trừ một số nguyên khỏi DATE là lùi số ngày đó.
2. Hai mệnh đề SUM(...) FILTER tạo cả hai tuần trong một lần quét.
3. Dùng biểu thức chưa làm tròn trong CASE để việc làm tròn không đẩy KPI qua ngưỡng.

## Query tham khảo

```sql
WITH r AS (SELECT MAX(report_date) AS last_day FROM kpi_daily),
w AS (
    SELECT k.kpi,
           SUM(k.amount) FILTER (WHERE k.report_date > r.last_day - 7) AS this_week,
           SUM(k.amount) FILTER (WHERE k.report_date <= r.last_day - 7 AND k.report_date > r.last_day - 14) AS last_week
    FROM kpi_daily k
    CROSS JOIN r
    GROUP BY k.kpi
)
SELECT kpi, this_week, last_week,
       ROUND((this_week - last_week) * 100.0 / last_week, 2) AS change_pct,
       CASE WHEN (this_week - last_week) * 100.0 / last_week >= 5 THEN 'up'
            WHEN (this_week - last_week) * 100.0 / last_week <= -5 THEN 'down'
            ELSE 'flat' END AS trend
FROM w
ORDER BY kpi;
```

## Lỗi thường gặp

- tạo cửa sổ 8 ngày (lệch một ngày)
- dùng > 5 / < −5, nên đúng ±5 % bị tính là flat

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
