## Hướng làm

1. `git pull --rebase` fetch về, rồi đặt lại các commit local lên trên `origin/main`.
2. Lịch sử tuyến tính nên `git push` chỉ là fast-forward với origin.
3. Không bao giờ `--force` lên nhánh dùng chung.

## Lời giải mẫu

```bash
git pull --rebase
git push
```

## Lỗi thường gặp

- pull bằng merge, nên main có thêm một merge commit
- force push và xóa mất commit của đồng đội trên origin

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
