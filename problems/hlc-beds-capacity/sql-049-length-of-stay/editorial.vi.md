## Hướng giải

1. Trừ hai ngày cho nhau sẽ ra số ngày nguyên.
2. `GREATEST(x, 1)` và `GREATEST(x, 0)` đặt mức sàn.

## Query tham khảo

```sql
WITH s AS (
    SELECT s.procedure, b.expected_days, GREATEST(s.discharged_on - s.admitted_on, 1) AS los
    FROM stays s JOIN benchmarks b ON b.procedure = s.procedure WHERE s.discharged_on IS NOT NULL
)
SELECT procedure, COUNT(*) AS stays, ROUND(AVG(los), 2) AS alos, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY los)::numeric, 1) AS median_los, expected_days,
       COUNT(*) FILTER (WHERE los > 2 * expected_days) AS long_stays, SUM(GREATEST(los - expected_days, 0)) AS excess_days
FROM s GROUP BY procedure, expected_days ORDER BY excess_days DESC, procedure;
```

## Lỗi thường gặp

- tính ca ra viện trong ngày là 0 ngày
- để ca nằm ngắn bù trừ cho ca nằm dài

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
