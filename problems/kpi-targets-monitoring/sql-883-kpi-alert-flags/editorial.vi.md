## Hướng giải

1. Khung `ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING` bao đúng 7 dòng trước đó.
2. Đếm số dòng của cùng khung để chỉ giữ ngày có baseline đầy đủ.
3. So sánh độ lệch tuyệt đối với ngưỡng trong CASE.

## Query tham khảo

```sql
WITH w AS (
    SELECT metric, day, value,
           AVG(value) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS baseline,
           COUNT(*) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS n
    FROM daily_kpi
)
SELECT metric, day, value, ROUND(baseline, 2) AS baseline,
       ROUND((value - baseline) * 100 / baseline, 2) AS deviation_pct,
       CASE WHEN ABS((value - baseline) * 100 / baseline) > 20 THEN 'ALERT' ELSE 'OK' END AS status
FROM w
WHERE n = 7
ORDER BY metric, day;
```

## Lỗi thường gặp

- cửa sổ tính cả ngày hiện tại (ngày bất thường làm loãng chính baseline của nó)
- chỉ gắn cờ khi giảm (deviation < -20)

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
