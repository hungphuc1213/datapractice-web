## Hướng làm

1. `git restore --staged <file>` đưa file ra khỏi staging area; nội dung trên ổ đĩa không đổi.
2. Sau đó commit phần còn lại đang được stage.

## Lời giải mẫu

```bash
git restore --staged secrets.env
git commit -m "Add pipeline config"
```

## Lỗi thường gặp

- xóa luôn secrets.env khỏi ổ đĩa thay vì chỉ bỏ stage
- commit mà không bỏ stage, nên file secret đi vào lịch sử

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
