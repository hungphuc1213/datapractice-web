## Hướng làm

1. Truy vấn trong: các học viên có một lượt ghi danh **đã trả tiền** ở mảng Data.
2. Truy vấn ngoài: mọi lượt ghi danh đã trả tiền của các học viên đó, dùng `learner_id IN (subquery)`.
3. `IN` trả về mỗi lượt ghi danh một lần. Một INNER JOIN với danh sách học viên có thể lặp lượt ghi danh khi học viên có nhiều lượt Data.
4. Sắp theo học viên, rồi theo lượt ghi danh.

## Câu truy vấn mẫu

```sql
SELECT
    enrollment_id,
    learner_id,
    track,
    paid_amount,
    enrolled_on
FROM enrollments
WHERE status = 'paid'
  AND learner_id IN (
        SELECT learner_id
        FROM enrollments
        WHERE track = 'Data'
          AND status = 'paid'
  )
ORDER BY learner_id, enrollment_id;
```

## Lỗi thường gặp

- INNER JOIN với các lượt ghi danh Data thay vì IN → lượt ghi danh bị lặp với học viên có nhiều lượt Data
- Lọc track ở truy vấn ngoài → chỉ trả về các lượt ghi danh Data, không phải toàn bộ lịch sử
- Subquery không lọc status → học viên có mọi lượt Data bị hoàn tiền vẫn lọt vào

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
