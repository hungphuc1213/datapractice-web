## Hướng làm

1. `echo nội dung >> file` thêm một dòng vào cuối; `>` sẽ ghi đè cả file.
2. Stage file đã sửa bằng `git add`, rồi commit.
3. `git diff` (trước khi stage) cho thấy dòng bạn vừa thêm.

## Lời giải mẫu

```bash
echo "-- reviewed by finance" >> report.sql
git add report.sql
git commit -m "Mark report as reviewed"
```

## Lỗi thường gặp

- dùng `>` thay vì `>>`, nên ghi đè cả file thay vì thêm vào cuối
- stage thay đổi nhưng không chạy `git commit`, nên lịch sử không thay đổi

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
