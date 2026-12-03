## Hướng làm

1. `git branch -m <cũ> <mới>` đổi tên nhánh; các commit giữ nguyên.
2. `git branch -d <tên>` chỉ xóa nhánh đã merge (an toàn); `-D` thì xóa cưỡng bức.

## Lời giải mẫu

```bash
git branch -m fix-typo fix/dashboard-typo
git branch -d old-experiment
```

## Lỗi thường gặp

- tạo nhánh mới từ main thay vì đổi tên: nhánh mới không có commit sửa lỗi và fix-typo vẫn còn
- đổi tên đúng nhưng không xóa old-experiment

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
