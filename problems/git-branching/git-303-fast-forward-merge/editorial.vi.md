## Hướng làm

1. Khi `main` chưa thay đổi, `git merge feature/dedupe` chỉ việc dời `main` lên phía trước.
2. `--ff-only` buộc git chỉ chấp nhận fast-forward.
3. Sau đó `git branch -d` xóa nhánh đã merge.

## Lời giải mẫu

```bash
git merge --ff-only feature/dedupe
git branch -d feature/dedupe
```

## Lỗi thường gặp

- dùng `--no-ff`, tạo merge commit thay vì fast-forward
- xóa cưỡng bức nhánh mà không merge: các commit của nó bị mất

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
