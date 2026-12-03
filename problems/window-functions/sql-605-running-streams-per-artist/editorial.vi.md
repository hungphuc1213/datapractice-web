## Hướng làm

1. Join `monthly_stats` với `tracks` để biết nghệ sĩ của mỗi dòng, và loại lượt nghe NULL.
2. Tổng lũy kế = `SUM(streams) OVER (PARTITION BY artist_id ORDER BY month, track_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)`.
3. Viết khung `ROWS` tường minh. Khung mặc định là RANGE, khiến mọi dòng cùng tháng có cùng một tổng thay vì cộng dần từng dòng.

## Câu truy vấn mẫu

```sql
SELECT
    t.artist_id,
    m.track_id,
    m.month,
    m.streams,
    SUM(m.streams) OVER (
        PARTITION BY t.artist_id
        ORDER BY m.month, m.track_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_streams
FROM monthly_stats m
INNER JOIN tracks t
    ON t.track_id = m.track_id
WHERE m.streams IS NOT NULL;
```

## Lỗi thường gặp

- ORDER BY month với khung RANGE mặc định → các dòng cùng tháng đều có cùng một tổng
- Giữ các dòng có streams là NULL
- Quên PARTITION BY → một tổng lũy kế chung cho mọi nghệ sĩ

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
