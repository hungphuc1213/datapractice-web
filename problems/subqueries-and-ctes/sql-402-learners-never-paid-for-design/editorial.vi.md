## Hướng làm

1. Bắt đầu từ `learners` và giữ những người **không** tồn tại lượt ghi danh Design đã trả tiền: `WHERE NOT EXISTS (SELECT 1 FROM enrollments e WHERE e.learner_id = l.learner_id AND e.track = 'Design' AND e.status = 'paid')`.
2. Học viên có mọi lượt Design đều bị hoàn tiền thì chưa từng trả tiền, nên phải nằm trong kết quả: bộ lọc trạng thái phải đặt bên trong subquery.
3. Nên dùng NOT EXISTS thay vì NOT IN: `enrollments.learner_id` có NULL (mã quà tặng), và NOT IN sẽ trả về 0 dòng.

## Câu truy vấn mẫu

```sql
SELECT
    l.learner_id,
    l.full_name
FROM learners l
WHERE NOT EXISTS (
    SELECT 1
    FROM enrollments e
    WHERE e.learner_id = l.learner_id
      AND e.track = 'Design'
      AND e.status = 'paid'
)
ORDER BY l.learner_id;
```

## Lỗi thường gặp

- Bỏ qua status → học viên có mọi lượt Design bị hoàn tiền bị loại sai
- LEFT JOIN + WHERE track <> 'Design' → người đã mua Design và cả mảng khác vẫn lọt vào
- NOT IN với subquery trả về NULL (chỗ học bằng mã quà tặng) → 0 dòng

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
