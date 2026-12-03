## Hướng làm

1. Bước 1 trong một CTE: doanh thu mỗi trạm = `SUM(fare)` của chuyến hoàn thành, join với `stations` để loại trạm không xác định.
2. Bước 2: so sánh mỗi trạm với trung bình của các doanh thu đó: `WHERE revenue > (SELECT AVG(revenue) FROM station_revenue)`.
3. Trung bình phải tính trên **doanh thu của trạm**, không phải trên cước từng chuyến: đó là hai cấp tổng hợp khác nhau.

## Câu truy vấn mẫu

```sql
WITH station_revenue AS (
    SELECT
        s.station_id,
        s.station_name,
        SUM(rd.fare) AS revenue
    FROM rides rd
    INNER JOIN stations s
        ON rd.station_id = s.station_id
    WHERE rd.ride_status = 'completed'
    GROUP BY s.station_id, s.station_name
)

SELECT
    station_id,
    station_name,
    revenue
FROM station_revenue
WHERE revenue > (SELECT AVG(revenue) FROM station_revenue);
```

## Lỗi thường gặp

- Tính trung bình trên các chuyến mà không join stations → trạm không xác định làm lệch trung bình
- So sánh doanh thu trạm với trung bình của từng chuyến (sai cấp tổng hợp)

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
