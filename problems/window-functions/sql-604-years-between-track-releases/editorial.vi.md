## Hướng làm

1. Bỏ qua các bài không có năm phát hành.
2. `LAG(release_year) OVER (PARTITION BY artist_id ORDER BY release_year, track_id)` trả về năm của bài liền trước của cùng nghệ sĩ.
3. Khoảng cách là `release_year - LAG(...)`. Bài đầu tiên của mỗi nghệ sĩ không có bài liền trước, nên cả hai giá trị giữ NULL (đừng thay bằng 0).

## Câu truy vấn mẫu

```sql
SELECT
    track_id,
    track_title,
    artist_id,
    release_year,
    LAG(release_year) OVER (PARTITION BY artist_id ORDER BY release_year, track_id) AS prev_release_year,
    release_year
      - LAG(release_year) OVER (PARTITION BY artist_id ORDER BY release_year, track_id) AS years_since_prev
FROM tracks
WHERE release_year IS NOT NULL;
```

## Lỗi thường gặp

- Sắp theo năm DESC → LAG trả về bài kế tiếp (muộn hơn) và khoảng cách bị âm
- COALESCE biến khoảng cách bị thiếu của bài đầu tiên thành 0 (NULL không phải 0)
- Quên PARTITION BY → bài liền trước bị lấy từ nghệ sĩ khác

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
