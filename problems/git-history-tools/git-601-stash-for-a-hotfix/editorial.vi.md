## Hướng làm

1. `git stash` lưu và gỡ các thay đổi chưa commit, để lại working tree sạch.
2. Làm hotfix trên nhánh riêng.
3. `git stash pop` áp dụng lại thay đổi và xóa nó khỏi stash.

## Lời giải mẫu

```bash
git stash
git switch -c hotfix/divide-by-zero
echo "SELECT * FROM orders WHERE amount > 0;" > report.sql
git add report.sql
git commit -m "Fix divide by zero"
git switch main
git stash pop
```

## Lỗi thường gặp

- không stash: bản hotfix ghi đè lên thay đổi đang làm dở, nên thay đổi đó bị mất
- dùng `git stash apply`, lấy lại thay đổi nhưng vẫn giữ mục trong stash

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
