## Hướng làm

1. Bắt đầu từ **mọi** khách và `LEFT JOIN` các chuyến của họ, để khách không có chuyến khớp vẫn được giữ (các cột chuyến thành NULL).
2. Đặt `ride_status = 'completed'` trong mệnh đề **ON**: chỉ chuyến hoàn thành mới được phép khớp.
3. Giữ các khách không khớp với chuyến nào: `WHERE rd.ride_id IS NULL` (anti-join).
4. Đừng dùng `NOT IN (SELECT rider_id FROM rides)`: `rides.rider_id` có NULL, và NOT IN gặp NULL sẽ không trả về dòng nào.

## Câu truy vấn mẫu

```sql
SELECT
    p.rider_id,
    p.rider_name
FROM riders p
LEFT JOIN rides rd
    ON p.rider_id = rd.rider_id
   AND rd.ride_status = 'completed'   -- filter in ON, not WHERE, to keep riders without completed ride
WHERE rd.ride_id IS NULL;
```

## Lỗi thường gặp

- Bỏ qua ride_status → sót các khách chỉ có chuyến bị hủy/hoàn tiền
- NOT IN với subquery trả về NULL → 0 dòng ngay khi có một rider_id là NULL
- Đặt ride_status = 'completed' ở WHERE sau LEFT JOIN → luôn ra 0 dòng

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
