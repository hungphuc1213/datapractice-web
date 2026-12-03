## Hướng làm

1. `git switch -c <tên>` tạo nhánh tại commit hiện tại và chuyển HEAD sang nhánh đó.
2. Từ đây commit chỉ đi vào nhánh mới.
3. `git switch main` để quay lại.

## Lời giải mẫu

```bash
git switch -c feature/churn-report
echo "SELECT * FROM churned_users;" > churn.sql
git add churn.sql
git commit -m "Add churn report"
git switch main
```

## Lỗi thường gặp

- commit trên main trước rồi mới tạo nhánh, nên main chứa luôn commit mới
- làm đúng nhưng không chuyển về main

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
