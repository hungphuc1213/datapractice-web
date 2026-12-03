## Hướng làm

1. Viết các pattern bằng `echo ... > .gitignore` (dòng đầu) và `>>` (các dòng sau).
2. `*.csv` khớp file CSV ở mọi thư mục.
3. .gitignore chỉ có tác dụng với file untracked: hãy viết nó trước khi stage bất cứ thứ gì khác.

## Lời giải mẫu

```bash
echo "*.csv" > .gitignore
echo ".env" >> .gitignore
git add .gitignore
git commit -m "Ignore data files and secrets"
```

## Lỗi thường gặp

- chạy `git add .` trước khi viết .gitignore: các file CSV và .env vẫn bị stage và commit
- bỏ qua file CSV nhưng quên `.env`, nên file secret vẫn hiện ra

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
