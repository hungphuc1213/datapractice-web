## Hướng làm

1. Lọc các dòng trước: bài phát hành từ 2020 và đã biết `monthly_streams`. Window function chạy **sau** WHERE, nên chỉ thấy các dòng này.
2. `AVG(monthly_streams) OVER ()` đặt trung bình của mọi dòng còn lại lên từng dòng; `OVER ()` rỗng nghĩa là một window = toàn bộ kết quả.
3. Làm tương tự với `MIN(...) OVER ()` và `MAX(...) OVER ()`, và làm tròn trung bình 2 chữ số thập phân.
4. Khác với GROUP BY, window function giữ mỗi bài hát là một dòng riêng.

## Câu truy vấn mẫu

```sql
SELECT
    track_id,
    track_title,
    monthly_streams,
    ROUND(AVG(monthly_streams) OVER (), 2) AS avg_streams,
    MIN(monthly_streams) OVER ()           AS min_streams,
    MAX(monthly_streams) OVER ()           AS max_streams
FROM tracks
WHERE release_year >= 2020
  AND monthly_streams IS NOT NULL;
```

## Lỗi thường gặp

- MIN / MAX dùng PARTITION BY genre thay vì OVER () → cực trị theo thể loại, không phải toàn danh mục
- Giữ các bài có monthly_streams là NULL
- Các con số danh mục tính trên cả bảng (gồm cả bài cũ) thay vì trên các dòng đã lọc

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
