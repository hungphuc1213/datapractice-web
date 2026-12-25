## Hướng giải

1. Bốn phép đếm có điều kiện trong một lần quét.
2. Chia cho headcount bình quân.
3. Đặt số người nghỉ cạnh tỷ lệ.

## Query tham khảo

```sql
WITH d AS (
    SELECT department,
           COUNT(*) FILTER (WHERE hire_date <= DATE '2025-01-01' AND (leave_date IS NULL OR leave_date > DATE '2025-01-01')) AS hc_start,
           COUNT(*) FILTER (WHERE hire_date <= DATE '2025-12-31' AND (leave_date IS NULL OR leave_date > DATE '2025-12-31')) AS hc_end,
           COUNT(*) FILTER (WHERE leave_date BETWEEN DATE '2025-01-02' AND DATE '2025-12-31') AS leavers,
           COUNT(*) FILTER (WHERE leave_date BETWEEN DATE '2025-01-02' AND DATE '2025-12-31' AND reason = 'resigned') AS voluntary
    FROM employees GROUP BY department
)
SELECT department, hc_start, hc_end, leavers, ROUND(leavers * 100.0 / NULLIF((hc_start + hc_end) / 2.0, 0), 1) AS turnover_pct,
       ROUND(voluntary * 100.0 / NULLIF((hc_start + hc_end) / 2.0, 0), 1) AS voluntary_pct
FROM d ORDER BY department;
```

## Lỗi thường gặp

- chia cho số nhân sự cuối năm thay vì bình quân
- đếm người nghỉ của mọi năm

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
