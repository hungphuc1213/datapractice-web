## Hướng làm

1. Chỉ giữ chuyến hoàn thành.
2. Gán mỗi chuyến vào một khoảng bằng `CASE`. Kiểm tra NULL trước ('Unknown'), rồi các biên theo thứ tự tăng dần: `< 3` Short, `<= 8` Medium, `<= 15` Long, còn lại Very Long.
3. Nhóm theo khoảng (`GROUP BY 1` chỉ cột được chọn đầu tiên) và tính số chuyến cùng các trung bình đã làm tròn.
4. Kiểm tra các biên: đúng 8 km là Medium, đúng 15 km là Long.

## Câu truy vấn mẫu

```sql
SELECT
    CASE
        WHEN distance_km IS NULL THEN 'Unknown'
        WHEN distance_km < 3 THEN 'Short'
        WHEN distance_km <= 8 THEN 'Medium'
        WHEN distance_km <= 15 THEN 'Long'
        ELSE 'Very Long'
    END                                  AS distance_band,
    COUNT(*)                             AS trip_count,
    ROUND(AVG(fare)::numeric, 2)         AS avg_fare,
    ROUND(AVG(duration_min)::numeric, 1) AS avg_duration_min
FROM trips
WHERE status = 'completed'
GROUP BY 1;
```

## Lỗi thường gặp

- Distance_km < 8 cho Medium → đúng 8 km rơi vào Long
- Quên status = 'completed' → yêu cầu bị hủy / khách không xuất hiện làm phình nhóm Unknown
- Không có nhánh NULL → chuyến mất GPS rơi vào ELSE 'Very Long'

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
