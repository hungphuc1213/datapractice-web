## Hướng làm

1. CTE: join `monthly_stats` → `tracks` → `artists` và giữ nghệ sĩ Indie có hãng đĩa, có lượt nghe.
2. Lượt nghe lũy kế theo nghệ sĩ: `SUM(streams) OVER (PARTITION BY artist_id ORDER BY month, track_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)`.
3. Dòng liền trước của cùng nghệ sĩ: `LAG(streams)` với cùng partition và thứ tự.
4. Xếp hạng các dòng của nghệ sĩ theo lượt nghe bằng `RANK()`, để lượt nghe bằng nhau cùng hạng. Sắp kết quả cuối theo nghệ sĩ, tháng, bài hát.

## Câu truy vấn mẫu

```sql
WITH selected AS (
    SELECT
        a.artist_id,
        a.artist_name,
        m.month,
        t.track_id,
        t.track_title,
        m.streams
    FROM monthly_stats m
    INNER JOIN tracks t
        ON t.track_id = m.track_id
    INNER JOIN artists a
        ON a.artist_id = t.artist_id
    WHERE a.genre = 'Indie'
      AND a.label IS NOT NULL
      AND m.streams IS NOT NULL
)
SELECT
    artist_id,
    artist_name,
    month,
    track_id,
    track_title,
    streams,
    SUM(streams) OVER (
        PARTITION BY artist_id
        ORDER BY month, track_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_streams,
    LAG(streams) OVER (PARTITION BY artist_id ORDER BY month, track_id) AS prev_streams,
    RANK() OVER (PARTITION BY artist_id ORDER BY streams DESC) AS streams_rank
FROM selected
ORDER BY artist_id, month, track_id;
```

## Lỗi thường gặp

- Tổng lũy kế sắp theo tháng với khung RANGE mặc định → các dòng cùng tháng có cùng một tổng
- Quên quy tắc label IS NOT NULL → tính cả nghệ sĩ Indie độc lập
- ROW_NUMBER cho streams_rank → các dòng bằng nhau bị khác hạng

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
