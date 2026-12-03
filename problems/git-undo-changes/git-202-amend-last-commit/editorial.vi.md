## Hướng làm

1. Stage file bị quên trước: `git add chart.sql`.
2. `git commit --amend -m "..."` thay commit gần nhất bằng snapshot đã stage và message mới.

## Lời giải mẫu

```bash
git add chart.sql
git commit --amend -m "Add monthly report"
```

## Lỗi thường gặp

- tạo commit thứ ba thay vì amend commit gần nhất
- sửa message nhưng quên stage chart.sql trước khi amend

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
