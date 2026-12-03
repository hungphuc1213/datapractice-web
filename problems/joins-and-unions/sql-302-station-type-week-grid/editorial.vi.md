## Hướng làm

1. Dựng lưới trống trước: các loại trạm khác nhau `CROSS JOIN report_weeks` cho mỗi cặp (loại, tuần) một dòng.
2. Tổng hợp chuyến hoàn thành theo (loại trạm, tuần). `DATE_TRUNC('week', ride_date)::date` trả về ngày Thứ Hai của tuần có chuyến.
3. `LEFT JOIN` các giá trị tổng hợp vào lưới để giữ các ô trống, và biến NULL của chúng thành 0 bằng `COALESCE`.
4. Sắp theo loại trạm, rồi tuần. Chuyến vào Thứ Hai kế tiếp chỉ thuộc tuần kế tiếp (khoảng nửa mở).

## Câu truy vấn mẫu

```sql
WITH station_types AS (
    -- one row per station_type, even if several stations share it
    SELECT DISTINCT station_type
    FROM stations
),
weekly AS (
    -- completed rides per (station_type, Monday-based week)
    SELECT
        s.station_type,
        DATE_TRUNC('week', rd.ride_date)::date AS week_start,
        COUNT(rd.ride_id)                      AS ride_count,
        SUM(rd.fare)                        AS total_revenue
    FROM rides rd
    INNER JOIN stations s
        ON rd.station_id = s.station_id
    WHERE rd.ride_status = 'completed'
    GROUP BY s.station_type, DATE_TRUNC('week', rd.ride_date)::date
)
SELECT
    c.station_type,
    w.week_start,
    COALESCE(wk.ride_count, 0)     AS ride_count,
    COALESCE(wk.total_revenue, 0) AS total_revenue
FROM station_types c
CROSS JOIN report_weeks w          -- every station_type x every report week
LEFT JOIN weekly wk
    ON wk.station_type = c.station_type
   AND wk.week_start = w.week_start
ORDER BY c.station_type, w.week_start;
```

## Lỗi thường gặp

- Ride_date BETWEEN week_start AND week_start + 7 → chuyến vào Thứ Hai kế tiếp bị tính vào hai tuần
- COUNT(*) sau LEFT JOIN → ô loại trạm-tuần trống có ride_count = 1 thay vì 0
- Ride_status = 'completed' ở WHERE sau LEFT JOIN → ô trống (và loại trạm không có chuyến hoàn thành) biến mất

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
