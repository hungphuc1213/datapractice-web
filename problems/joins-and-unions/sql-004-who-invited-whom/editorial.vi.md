## Hướng làm

1. Người mời là một dòng khác của cùng bảng, nên join `riders` với chính nó bằng hai alias: `p` (khách) và `inv` (người mời).
2. Điều kiện join: `invited_by` của khách bằng `rider_id` của người mời (`p.invited_by = inv.rider_id`). Đảo ngược sẽ trả về những người mà khách đã mời.
3. Dùng `LEFT JOIN` để khách không có người mời, hoặc có người mời không còn tồn tại, vẫn nằm trong kết quả với `inviter_name` = NULL.

## Câu truy vấn mẫu

```sql
SELECT
    p.rider_id,
    p.rider_name AS rider_name,
    inv.rider_name AS inviter_name
FROM riders p
LEFT JOIN riders inv
    ON p.invited_by = inv.rider_id;
```

## Lỗi thường gặp

- INNER JOIN → khách không có người mời biến mất
- Đảo điều kiện join (p.rider_id = inv.invited_by) → trả về những người khách đã mời, không phải người mời họ

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
