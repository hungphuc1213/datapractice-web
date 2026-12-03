## Hướng làm

1. Join `ratings` với `tracks` để lấy tên bài và chỉ giữ điểm đáng tin: khác NULL và ít nhất 50 lượt bình chọn.
2. Xếp hạng bằng ba hàm trên cùng một thứ tự (`avg_score DESC`):
3. `ROW_NUMBER()` cho 1, 2, 3... không có bằng nhau, nên thêm `track_id` vào ORDER BY để kết quả ổn định; `RANK()` cho các giá trị bằng nhau cùng số rồi bỏ qua (1, 1, 3); `DENSE_RANK()` cho các giá trị bằng nhau cùng số mà không bỏ qua (1, 1, 2).

## Câu truy vấn mẫu

```sql
SELECT
    t.track_id,
    t.track_title,
    r.avg_score,
    ROW_NUMBER() OVER (ORDER BY r.avg_score DESC, t.track_id) AS row_num,
    RANK()       OVER (ORDER BY r.avg_score DESC)             AS score_rank,
    DENSE_RANK() OVER (ORDER BY r.avg_score DESC)             AS score_dense_rank
FROM ratings r
INNER JOIN tracks t
    ON t.track_id = r.track_id
WHERE r.avg_score IS NOT NULL
  AND r.votes >= 50;
```

## Lỗi thường gặp

- Quên quy tắc votes >= 50 → các bài thừa chiếm vị trí
- Gán RANK và DENSE_RANK vào sai cột
- ROW_NUMBER phân định theo track_title thay vì track_id

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
