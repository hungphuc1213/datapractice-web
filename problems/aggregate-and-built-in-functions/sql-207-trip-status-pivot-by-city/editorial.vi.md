## Hướng làm

1. Nhóm theo thành phố; `COUNT(*)` cho mọi yêu cầu.
2. Xoay các trạng thái thành cột bằng phép đếm có điều kiện: `COUNT(*) FILTER (WHERE status = 'completed')`, tương tự cho cancelled và no_show.
3. Phần trăm có tip = số chuyến có `tip > 0` chia cho số chuyến **hoàn thành**. Dùng `100.0 *` để tránh chia số nguyên.
4. Bảo vệ phép chia bằng `NULLIF(mẫu số, 0)` để thành phố không có chuyến hoàn thành cho ra NULL thay vì lỗi, rồi `ROUND(..., 1)`.

## Câu truy vấn mẫu

```sql
SELECT
    city,
    COUNT(*)                                       AS total_requests,
    COUNT(*) FILTER (WHERE status = 'completed')   AS completed_trips,
    COUNT(*) FILTER (WHERE status = 'cancelled')   AS cancelled_trips,
    COUNT(*) FILTER (WHERE status = 'no_show')     AS no_show_trips,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE tip > 0)
        / NULLIF(COUNT(*) FILTER (WHERE status = 'completed'), 0)
    , 1)                                           AS tipped_pct
FROM trips
GROUP BY city
ORDER BY city;
```

## Lỗi thường gặp

- 100 * int / int → phần trăm bị cắt thành số nguyên
- Chia cho mọi yêu cầu thay vì số chuyến hoàn thành
- COUNT(tip) làm số chuyến có tip → tip 0.00 cũng bị tính là có tip

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
