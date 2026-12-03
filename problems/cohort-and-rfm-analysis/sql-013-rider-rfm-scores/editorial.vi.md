## Hướng làm

1. Làm sạch trước: chỉ chuyến hoàn thành có khách xác định. Mọi bước sau dùng CTE này.
2. Ngày snapshot = ngày đi hợp lệ muộn nhất + 1 (`MAX(ride_date) + 1`); không dùng CURRENT_DATE, dữ liệu là dữ liệu lịch sử.
3. Theo từng khách: recency = snapshot - chuyến gần nhất (DATE - DATE ra số ngày), frequency = số chuyến khác nhau, monetary = tổng cước.
4. Chấm điểm 1–5 bằng `NTILE(5)`. Recency sắp DESC (khách đi gần đây có recency nhỏ và phải được 5); `rider_id` phân định khi bằng nhau để kết quả ổn định. Ghép ba điểm thành `rfm_code`.

## Câu truy vấn mẫu

```sql
WITH valid_rides AS (
    SELECT
        ride_id,
        rider_id,
        ride_date,
        fare
    FROM rides
    WHERE ride_status = 'completed'
      AND rider_id IS NOT NULL
),

snapshot AS (
    SELECT MAX(ride_date) + 1 AS snapshot_date   -- DATE + INTEGER = DATE
    FROM valid_rides
),

rfm_raw AS (
    SELECT
        v.rider_id,
        s.snapshot_date - MAX(v.ride_date) AS recency_days,   -- DATE - DATE = INTEGER days
        COUNT(DISTINCT v.ride_id)          AS frequency,
        SUM(v.fare)                     AS monetary
    FROM valid_rides v
    CROSS JOIN snapshot s
    GROUP BY v.rider_id, s.snapshot_date
),

rfm_score AS (
    SELECT
        *,
        NTILE(5) OVER (ORDER BY recency_days DESC, rider_id ASC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC, rider_id ASC)     AS f_score,
        NTILE(5) OVER (ORDER BY monetary ASC, rider_id ASC)      AS m_score
    FROM rfm_raw
)

SELECT
    rider_id,
    recency_days,
    frequency,
    monetary,
    r_score,
    f_score,
    m_score,
    CAST(r_score AS TEXT) || CAST(f_score AS TEXT) || CAST(m_score AS TEXT) AS rfm_code
FROM rfm_score;
```

## Lỗi thường gặp

- Không lọc ride_status → chuyến bị hủy/hoàn tiền lọt vào R, F và M
- Sắp recency tăng dần → khách gần đây nhất bị điểm 1 (bị đảo ngược)
- Snapshot_date = MAX(ride_date) (quên + 1 ngày) → recency lệch một ngày

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
