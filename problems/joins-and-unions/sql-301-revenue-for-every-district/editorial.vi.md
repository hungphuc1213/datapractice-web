## Hướng làm

1. Mọi quận phải xuất hiện, nên `districts` phải là phía được giữ của outer join: `rides JOIN stations ... RIGHT JOIN districts` (hoặc cùng chuỗi đó viết bằng LEFT JOIN bắt đầu từ districts).
2. Đặt bộ lọc trạng thái hoàn thành trong mệnh đề ON của phần bên trong; đặt ở WHERE sẽ xóa các quận không có chuyến hoàn thành.
3. Nhóm theo `district_id` (hai quận có thể trùng tên).
4. `COUNT(DISTINCT s.station_id)` đếm các trạm có ít nhất một chuyến hoàn thành; `COUNT(rd.ride_id)` và `COALESCE(SUM(rd.fare), 0)` cho 0 với quận trống.

## Câu truy vấn mẫu

```sql
SELECT
    d.district_id,
    d.district_name,
    COUNT(DISTINCT s.station_id)  AS station_count,
    COUNT(rd.ride_id)                AS ride_count,
    COALESCE(SUM(rd.fare), 0)     AS total_revenue
FROM rides rd
INNER JOIN stations s
    ON rd.station_id = s.station_id
   AND rd.ride_status = 'completed'        -- filter before the outer join, not in WHERE
RIGHT JOIN districts d        -- keeps every district, even without completed rides
    ON s.district_id = d.district_id
GROUP BY d.district_id, d.district_name;
```

## Lỗi thường gặp

- districts LEFT JOIN stations LEFT JOIN rides, rồi COUNT(DISTINCT s.station_id) → đếm cả trạm không có chuyến hoàn thành
- rides LEFT JOIN stations LEFT JOIN districts → mất các quận trống và chuyến không gắn được quận tạo thành dòng quận NULL
- Đặt ride_status = 'completed' ở WHERE sau RIGHT JOIN → quận không có chuyến hoàn thành biến mất

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
