## Hướng làm

1. Loại các bài không có thể loại hoặc không có lượt nghe.
2. `AVG(monthly_streams) OVER (PARTITION BY genre)` tính trung bình trong mỗi thể loại và lặp lại nó ở mọi bài của thể loại đó.
3. Chênh lệch là `monthly_streams - trung bình thể loại` (dương = trên trung bình). Làm tròn cả hai 2 chữ số thập phân.

## Câu truy vấn mẫu

```sql
SELECT
    track_id,
    track_title,
    genre,
    monthly_streams,
    ROUND(AVG(monthly_streams) OVER (PARTITION BY genre), 2)                   AS genre_avg_streams,
    ROUND(monthly_streams - AVG(monthly_streams) OVER (PARTITION BY genre), 2) AS diff_from_avg
FROM tracks
WHERE genre IS NOT NULL
  AND monthly_streams IS NOT NULL;
```

## Lỗi thường gặp

- Dùng OVER () → so với trung bình toàn danh mục thay vì trung bình thể loại
- Quên lọc thể loại → các bài chưa gắn thẻ tạo thành nhóm riêng
- Chênh lệch tính bằng trung bình trừ lượt nghe (bị đảo dấu)

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
