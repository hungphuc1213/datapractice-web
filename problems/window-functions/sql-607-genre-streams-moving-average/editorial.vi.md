## Hướng làm

1. CTE: tổng lượt nghe theo (thể loại, tháng), join `monthly_stats` với `tracks` để lấy thể loại.
2. Trung bình trượt trên tháng hiện tại và hai dòng trước đó: `AVG(total_streams) OVER (PARTITION BY genre ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)`.
3. Dùng `ROWS`, không dùng khung mặc định (sẽ ra trung bình lũy kế). Làm tròn 2 chữ số thập phân.

## Câu truy vấn mẫu

```sql
WITH genre_month AS (
    SELECT
        t.genre,
        m.month,
        SUM(m.streams) AS total_streams
    FROM monthly_stats m
    INNER JOIN tracks t
        ON t.track_id = m.track_id
    WHERE t.genre IS NOT NULL
      AND m.streams IS NOT NULL
    GROUP BY t.genre, m.month
)
SELECT
    genre,
    month,
    total_streams,
    ROUND(AVG(total_streams) OVER (
        PARTITION BY genre
        ORDER BY month
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ), 2) AS moving_avg_3
FROM genre_month;
```

## Lỗi thường gặp

- Không có khung → trung bình lũy kế từ tháng đầu tiên của thể loại
- Quên PARTITION BY genre → window trộn các dòng của nhiều thể loại
- RANGE BETWEEN INTERVAL '2 months' PRECEDING → khung theo lịch, sai khi bị thiếu tháng

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
