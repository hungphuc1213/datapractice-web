## Hướng giải

1. `COUNT(DISTINCT session_id)` cho từng bước.
2. `CASE` đánh số bước để sắp xếp.
3. `LAG` đọc giá trị của bước trước.

## Query tham khảo

```sql
WITH s AS (
    SELECT event_type AS step, CASE event_type WHEN 'visit' THEN 1 WHEN 'product' THEN 2 WHEN 'cart' THEN 3 ELSE 4 END AS step_no,
           COUNT(DISTINCT session_id) AS sessions
    FROM events GROUP BY event_type
)
SELECT step_no, step, sessions, ROUND(sessions * 100.0 / LAG(sessions) OVER (ORDER BY step_no), 1) AS step_rate_pct,
       LAG(sessions) OVER (ORDER BY step_no) - sessions AS lost
FROM s ORDER BY step_no;
```

## Lỗi thường gặp

- đếm sự kiện: người mở ba sản phẩm bị đếm ba lần
- chia cho số visit nên không thấy bước yếu nhất

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
