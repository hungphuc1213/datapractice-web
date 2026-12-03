## Hướng làm

1. Đứng ở `feature/new-metrics` và chạy `git merge main`.
2. Lúc này `--ours` là nhánh feature của bạn và `--theirs` là `main`.
3. `git checkout --ours metrics.yml`, `git add`, `git commit -m "..."`.

## Lời giải mẫu

```bash
git merge main
git checkout --ours metrics.yml
git add metrics.yml
git commit -m "Merge main into feature/new-metrics"
```

## Lỗi thường gặp

- giữ phiên bản của main (`--theirs`): định nghĩa mới của bạn bị mất
- merge feature vào main thay vì cập nhật nhánh feature

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
