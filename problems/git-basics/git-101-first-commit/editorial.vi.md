## Hướng làm

1. `git add <file> <file>` chỉ stage đúng các file bạn liệt kê.
2. `git commit -m "..."` ghi lại snapshot đã stage.
3. Chạy `git status` trước khi commit để xem những gì sẽ được đưa vào.

## Lời giải mẫu

```bash
git add report.sql README.md
git commit -m "Add revenue report"
```

## Lỗi thường gặp

- stage tất cả bằng `git add .`, nên file nháp cũng bị commit
- quên stage README.md

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
