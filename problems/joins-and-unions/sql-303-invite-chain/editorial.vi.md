## Hướng làm

1. Join `riders` với chính nó ba lần bằng các alias khác nhau: `inv` = người mời, `ginv` = người mời của người mời, `invitee` = những người khách này đã mời.
2. Mỗi cấp đi từ cấp trước: `p.invited_by = inv.rider_id`, rồi `inv.invited_by = ginv.rider_id`.
3. Mọi phép join đều là LEFT JOIN để mọi khách được giữ, kể cả khi không có người mời (còn tồn tại).
4. Nhóm theo khách và hai tên, rồi đếm người được mời bằng `COUNT(invitee.rider_id)` để khách không mời ai có giá trị 0.

## Câu truy vấn mẫu

```sql
SELECT
    p.rider_id,
    p.rider_name,
    inv.rider_name       AS inviter_name,
    ginv.rider_name      AS grand_inviter_name,
    COUNT(invitee.rider_id)  AS direct_invite_count
FROM riders p
LEFT JOIN riders inv                  -- level 1: who invited p
    ON p.invited_by = inv.rider_id
LEFT JOIN riders ginv                 -- level 2: who invited p's inviter
    ON inv.invited_by = ginv.rider_id
LEFT JOIN riders invitee                  -- people p invited directly
    ON invitee.invited_by = p.rider_id
GROUP BY p.rider_id, p.rider_name, inv.rider_name, ginv.rider_name;
```

## Lỗi thường gặp

- COUNT(*) thay cho COUNT(invitee.rider_id) → khách không mời ai có giá trị 1
- Self join lần hai dùng p.invited_by thay vì inv.invited_by → grand_inviter_name lặp lại người mời
- INNER JOIN cho người mời của người mời → khách có người mời không có người mời (còn tồn tại) bị biến mất

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
