## Hướng làm

1. `git merge` dừng lại với CONFLICT ở `config.yml`.
2. Khi merge, `--ours` là nhánh hiện tại (`main`) và `--theirs` là nhánh đang được merge vào.
3. `git checkout --theirs config.yml`, rồi `git add` và `git commit -m "..."` để hoàn tất merge.

## Lời giải mẫu

```bash
git merge feature/alert-threshold
git checkout --theirs config.yml
git add config.yml
git commit -m "Merge alert threshold"
```

## Lỗi thường gặp

- giữ `--ours` (phiên bản của main) thay vì `--theirs`
- commit file khi vẫn còn conflict marker bên trong

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
