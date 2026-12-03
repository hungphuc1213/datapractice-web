## Hướng làm

1. Trong một CTE, đánh số các bài trong mỗi thể loại: `ROW_NUMBER() OVER (PARTITION BY genre ORDER BY monthly_streams DESC, track_id)`.
2. Loại lượt nghe NULL trước: trong PostgreSQL NULL đứng đầu khi sắp DESC và sẽ chiếm các vị trí top.
3. Giữ `position <= 2` ở truy vấn ngoài (không thể lọc window function trong cùng WHERE). `ROW_NUMBER` đảm bảo đúng hai dòng mỗi thể loại kể cả khi bằng nhau.

## Câu truy vấn mẫu

```sql
WITH ranked AS (
    SELECT
        genre,
        track_id,
        track_title,
        monthly_streams,
        ROW_NUMBER() OVER (PARTITION BY genre ORDER BY monthly_streams DESC, track_id) AS position
    FROM tracks
    WHERE genre IS NOT NULL
      AND monthly_streams IS NOT NULL
)
SELECT genre, position, track_id, track_title, monthly_streams
FROM ranked
WHERE position <= 2
ORDER BY genre, position;
```

## Lỗi thường gặp

- ORDER BY ... LIMIT 2 → top 2 của toàn danh mục, không phải theo thể loại
- Không lọc NULL ở monthly_streams → NULL đứng đầu khi sắp DESC trong PostgreSQL và chiếm các vị trí top
- RANK thay cho ROW_NUMBER → nhiều hơn 2 bài khi lượt nghe bằng nhau

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
