## Hướng làm

1. Bên trong một bảng dẫn xuất (subquery trong FROM), tổng hợp các lượt đã trả tiền theo học viên: số lượt và tổng tiền.
2. Join bảng dẫn xuất với `learners` để lấy tên.
3. Lọc trên giá trị **đã tổng hợp**: ít nhất 3 lượt đã trả tiền và tổng ít nhất 200 (`>=`).
4. Lọc `paid_amount >= 200` trên từng lượt trước khi tổng hợp là trả lời một câu hỏi khác.

## Câu truy vấn mẫu

```sql
SELECT
    l.learner_id,
    l.full_name,
    s.paid_enrollments,
    s.total_paid
FROM (
    SELECT
        learner_id,
        COUNT(*) AS paid_enrollments,
        SUM(paid_amount) AS total_paid
    FROM enrollments
    WHERE status = 'paid'
      AND learner_id IS NOT NULL
    GROUP BY learner_id
) AS s
INNER JOIN learners l
    ON l.learner_id = s.learner_id
WHERE s.paid_enrollments >= 3
  AND s.total_paid >= 200
ORDER BY l.learner_id;
```

## Lỗi thường gặp

- Đặt paid_amount >= 200 cho từng lượt ghi danh (WHERE) thay vì cho tổng đã tổng hợp
- Total_paid > 200 → mất học viên trả đúng 200 USD
- Quên status = 'paid' → lượt ghi danh bị hoàn tiền vẫn được đếm và cộng

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
