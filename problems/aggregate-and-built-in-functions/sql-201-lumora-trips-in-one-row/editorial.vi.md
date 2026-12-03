## Hướng làm

1. Chỉ giữ các chuyến ở Lumora: `WHERE city = 'Lumora'`.
2. Kết quả là một dòng duy nhất, nên dùng hàm tổng hợp mà không cần `GROUP BY`.
3. `COUNT(*)` đếm mọi yêu cầu; `COUNT(fare)` chỉ đếm các chuyến có cước (chuyến hoàn thành), vì COUNT(column) bỏ qua NULL.
4. `SUM`, `AVG`, `MIN`, `MAX` cũng bỏ qua NULL. Làm tròn trung bình bằng `ROUND(AVG(x)::numeric, 2)`.

## Câu truy vấn mẫu

```sql
SELECT
    COUNT(*)                          AS total_trips,
    COUNT(fare)                       AS completed_trips,
    COUNT(rating)                     AS rated_trips,
    SUM(fare)                         AS total_fare,
    ROUND(AVG(fare)::numeric, 2)      AS avg_fare,
    ROUND(AVG(rating)::numeric, 2)    AS avg_rating,
    MAX(distance_km)                  AS max_distance_km,
    MIN(requested_at)                 AS first_request_at,
    MAX(requested_at)                 AS last_request_at
FROM trips
WHERE city = 'Lumora';
```

## Lỗi thường gặp

- COALESCE(fare, 0) bên trong AVG → các yêu cầu không hoàn thành kéo trung bình xuống
- Dùng COUNT(*) cho completed_trips → đếm cả yêu cầu bị hủy / khách không xuất hiện
- Quên WHERE city = 'Lumora' → tổng hợp mọi thành phố

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
