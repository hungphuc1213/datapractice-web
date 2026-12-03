## Hướng làm

1. Chỉ giữ các chuyến ở Brightwater.
2. Tạo nhãn bằng `CASE WHEN ... THEN ... END`, kiểm tra trường hợp NULL trước: không có thời lượng nghĩa là 'Not Completed'.
3. Sau đó so sánh thời lượng với ETA: ngắn hơn là 'Early', dài hơn là 'Late', còn lại là 'On Time'.
4. Độ lớn chênh lệch là hiệu tuyệt đối: `ABS(duration_min - eta_min)` (NULL với chuyến không hoàn thành).

## Câu truy vấn mẫu

```sql
SELECT
    trip_id,
    service_tier,
    status,
    CASE
        WHEN duration_min IS NULL THEN 'Not Completed'
        WHEN duration_min < eta_min THEN 'Early'
        WHEN duration_min > eta_min THEN 'Late'
        ELSE 'On Time'
    END                           AS punctuality,
    ABS(duration_min - eta_min)   AS eta_gap_min
FROM trips
WHERE city = 'Brightwater';
```

## Lỗi thường gặp

- Không có nhánh NULL → chuyến không hoàn thành rơi vào ELSE 'On Time'
- Chênh lệch không có ABS → giá trị âm với chuyến về sớm
- >= cho Late → chuyến đúng giờ bị gắn nhãn Late

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
