## Hướng làm

1. `git pull` = `git fetch` + merge `origin/main` (ở đây là fast-forward).
2. Commit thay đổi của bạn lên trên, rồi `git push` (upstream đã được đặt sẵn).

## Lời giải mẫu

```bash
git pull
echo "Reviewed sales query" > notes.md
git add notes.md
git commit -m "Add review notes"
git push
```

## Lỗi thường gặp

- commit trước khi pull: `git pull` sau đó tạo thêm một merge commit trên main thay vì lịch sử thẳng
- commit trên máy nhưng không push

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
