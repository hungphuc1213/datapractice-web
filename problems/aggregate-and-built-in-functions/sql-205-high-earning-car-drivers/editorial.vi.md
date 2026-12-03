## Hướng làm

1. Bộ lọc dòng đặt ở `WHERE`: chỉ chuyến hoàn thành, và chỉ các hạng ô tô (`service_tier IN ('Car', 'Car XL')`).
2. Nhóm theo `driver_id` và tính số chuyến, tổng và cước trung bình đã làm tròn.
3. Bộ lọc nhóm đặt ở `HAVING`: ít nhất 3 chuyến ô tô và cước trung bình **ít nhất** 12 (`>= 12`).
4. Nhớ thứ tự: WHERE lọc dòng trước khi nhóm, HAVING lọc nhóm sau khi tổng hợp.

## Câu truy vấn mẫu

```sql
SELECT
    driver_id,
    COUNT(*)                     AS car_trips,
    SUM(fare)                    AS total_fare,
    ROUND(AVG(fare)::numeric, 2) AS avg_fare
FROM trips
WHERE status = 'completed'
  AND service_tier IN ('Car', 'Car XL')
GROUP BY driver_id
HAVING COUNT(*) >= 3
   AND AVG(fare) >= 12;
```

## Lỗi thường gặp

- Không lọc trạng thái → yêu cầu bị hủy / khách không xuất hiện bị tính là chuyến
- Quên lọc hạng ô tô → tính cả chuyến Bike
- AVG(fare) > 12 → loại mất tài xế có trung bình đúng 12.00

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
