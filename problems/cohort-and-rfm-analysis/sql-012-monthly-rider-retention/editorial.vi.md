## Hướng làm

1. CTE `valid_rides`: các chuyến hoàn thành có khách xác định, rút gọn về tháng (`DATE_TRUNC('month', ride_date)`).
2. CTE `rider_cohort`: cohort của mỗi khách là tháng của chuyến hoàn thành đầu tiên, `MIN(ride_month)`.
3. CTE `activity`: với mỗi cặp (khách, tháng) có hoạt động, tính `month_number` theo tháng lịch: `(chênh lệch năm) * 12 + (chênh lệch tháng)`. Chia số ngày cho 30 cho kết quả sai ở ranh giới tháng.
4. Đếm quy mô cohort, rồi nhóm hoạt động theo (cohort, month_number): `COUNT(DISTINCT rider_id)` khách hoạt động và `ROUND(active * 100.0 / cohort_size, 2)`.

## Câu truy vấn mẫu

```sql
WITH valid_rides AS (
    SELECT
        rider_id,
        CAST(DATE_TRUNC('month', ride_date) AS DATE) AS ride_month
    FROM rides
    WHERE ride_status = 'completed'
      AND rider_id IS NOT NULL
),

rider_cohort AS (
    SELECT
        rider_id,
        MIN(ride_month) AS cohort_start
    FROM valid_rides
    GROUP BY rider_id
),

activity AS (
    SELECT DISTINCT
        v.rider_id,
        c.cohort_start,
        CAST(
            (EXTRACT(YEAR FROM v.ride_month) - EXTRACT(YEAR FROM c.cohort_start)) * 12
          + (EXTRACT(MONTH FROM v.ride_month) - EXTRACT(MONTH FROM c.cohort_start))
        AS INTEGER) AS month_number
    FROM valid_rides v
    INNER JOIN rider_cohort c
        ON v.rider_id = c.rider_id
),

cohort_size AS (
    SELECT
        cohort_start,
        COUNT(*) AS cohort_size
    FROM rider_cohort
    GROUP BY cohort_start
)

SELECT
    TO_CHAR(a.cohort_start, 'YYYY-MM')                          AS cohort_month,
    a.month_number,
    s.cohort_size,
    COUNT(DISTINCT a.rider_id)                                   AS active_riders,
    ROUND(COUNT(DISTINCT a.rider_id) * 100.0 / s.cohort_size, 2) AS retention_pct
FROM activity a
INNER JOIN cohort_size s
    ON a.cohort_start = s.cohort_start
GROUP BY a.cohort_start, a.month_number, s.cohort_size;
```

## Lỗi thường gặp

- Cohort dựa trên mọi chuyến (kể cả bị hủy) → khách rơi vào sai cohort
- Đếm số chuyến thay vì số khách khác nhau
- month_number = số ngày / 30 → sai ở ranh giới tháng (31/1 → 1/2 ra 0)

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
