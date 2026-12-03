## Hướng làm

1. `HEAD~1` là commit ngay trước commit cuối.
2. `git revert --no-edit HEAD~1` thêm một commit hoàn tác nó, với message mặc định `Revert "..."`.
3. Revert giữ nguyên lịch sử nên an toàn trên nhánh dùng chung; `reset` thì viết lại lịch sử.

## Lời giải mẫu

```bash
git revert --no-edit HEAD~1
```

## Lỗi thường gặp

- dùng `git reset --hard`, xóa luôn hai commit cuối khỏi lịch sử thay vì thêm một commit revert
- revert commit cuối (README) thay vì commit ngay trước nó

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
