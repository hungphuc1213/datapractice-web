## Hướng làm

1. Mọi khách phải xuất hiện, nên bắt đầu từ `riders` và `LEFT JOIN rides`.
2. Đặt bộ lọc trạng thái trong mệnh đề ON; đặt ở WHERE sẽ xóa các khách không có chuyến hoàn thành.
3. Nhóm theo các cột của khách. `COUNT(rd.ride_id)` chỉ đếm các dòng khớp thật (0 với khách không có chuyến), khác với `COUNT(*)` sẽ ra 1.
4. `SUM` trên tập rỗng là NULL, nên bọc lại: `COALESCE(SUM(rd.fare), 0)`.

## Câu truy vấn mẫu

```sql
SELECT
    p.rider_id,
    p.rider_name,
    p.home_district,
    COALESCE(SUM(rd.fare), 0) AS total_fare,
    COUNT(rd.ride_id)            AS completed_ride_count
FROM riders p
LEFT JOIN rides rd
    ON p.rider_id = rd.rider_id
   AND rd.ride_status = 'completed'
GROUP BY p.rider_id, p.rider_name, p.home_district;
```

## Lỗi thường gặp

- COUNT(*) thay cho COUNT(rd.ride_id) → khách không có chuyến bị tính là 1
- INNER JOIN → khách không có chuyến biến mất
- Không có COALESCE → total_fare là NULL thay vì 0

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
