## Hướng làm

1. Mỗi chuyến cần loại trạm của nó, nên join `rides` với `stations` theo `station_id`.
2. Dùng `INNER JOIN`: chuyến có trạm không tồn tại trong `stations` không có loại trạm và phải bị bỏ qua.
3. Chỉ giữ chuyến hoàn thành: `WHERE ride_status = 'completed'`.
4. Nhóm theo `station_type`, rồi `SUM(fare)` cho doanh thu và `COUNT(ride_id)` cho số chuyến.

## Câu truy vấn mẫu

```sql
SELECT
    s.station_type,
    SUM(rd.fare)   AS total_revenue,
    COUNT(rd.ride_id) AS ride_count
FROM rides rd
INNER JOIN stations s
    ON rd.station_id = s.station_id
WHERE rd.ride_status = 'completed'
GROUP BY s.station_type;
```

## Lỗi thường gặp

- LEFT JOIN từ rides → thêm một dòng station_type = NULL cho các trạm không tồn tại
- Quên lọc ride_status = 'completed'

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
