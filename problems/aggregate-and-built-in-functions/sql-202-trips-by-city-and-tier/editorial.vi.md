## Hướng làm

1. Nhóm theo hai chiều: `GROUP BY city, service_tier`.
2. `COUNT(*)` cho số chuyến được yêu cầu trong nhóm.
3. Đếm chuyến hoàn thành mà không làm mất dòng: `COUNT(*) FILTER (WHERE status = 'completed')`. Lọc ở WHERE sẽ xóa các yêu cầu khác và thậm chí cả nhóm.
4. `SUM(fare)` là NULL với nhóm không có cước nào, nên bọc lại: `COALESCE(SUM(fare), 0)`, tương tự với tip.

## Câu truy vấn mẫu

```sql
SELECT
    city,
    service_tier,
    COUNT(*)                                      AS trips_requested,
    COUNT(*) FILTER (WHERE status = 'completed')  AS trips_completed,
    COALESCE(SUM(fare), 0)                        AS total_fare,
    COALESCE(SUM(tip), 0)                         AS total_tips
FROM trips
GROUP BY city, service_tier;
```

## Lỗi thường gặp

- Dùng COUNT(*) cho trips_completed → đếm mọi yêu cầu
- Lọc chuyến hoàn thành ở WHERE → sai trips_requested và các nhóm không có chuyến hoàn thành biến mất
- SUM không có COALESCE → NULL thay vì 0 với nhóm không có chuyến hoàn thành

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
