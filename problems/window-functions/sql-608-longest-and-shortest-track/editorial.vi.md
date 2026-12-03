## Hướng làm

1. Bỏ qua các bài không có độ dài. Sắp các bài của mỗi nghệ sĩ theo `length_sec DESC, track_id` (track_id phân định khi bằng nhau).
2. `FIRST_VALUE(track_title)` theo thứ tự đó là bài dài nhất; `LAST_VALUE(track_title)` là bài ngắn nhất.
3. LAST_VALUE cần khung đầy đủ `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`. Với khung mặc định, window dừng ở dòng hiện tại, nên LAST_VALUE chỉ trả về chính bài hiện tại.

## Câu truy vấn mẫu

```sql
SELECT
    track_id,
    track_title,
    artist_id,
    length_sec,
    FIRST_VALUE(track_title) OVER (
        PARTITION BY artist_id
        ORDER BY length_sec DESC, track_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
    ) AS longest_title,
    LAST_VALUE(track_title) OVER (
        PARTITION BY artist_id
        ORDER BY length_sec DESC, track_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
    ) AS shortest_title
FROM tracks
WHERE length_sec IS NOT NULL;
```

## Lỗi thường gặp

- Sắp theo độ dài ASC và đổi chỗ hai hàm → khi độ dài bằng nhau, cách phân định chọn sai bài
- LAST_VALUE không có khung → trả về bài hiện tại thay vì bài ngắn nhất
- Giữ độ dài NULL → chúng đứng đầu khi sắp DESC và trở thành bài 'dài nhất'

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
