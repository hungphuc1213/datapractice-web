## Hướng làm

1. `git rebase main` (khi đứng ở nhánh feature) đặt lại các commit của nhánh lên trên `main`.
2. `git switch main` + `git merge --ff-only feature/scoring` dời `main` lên phía trước.
3. `git tag v1.2` gắn tag cho commit mà HEAD đang trỏ tới: làm bước này cuối cùng, ở `main`.

## Lời giải mẫu

```bash
git rebase main
git switch main
git merge --ff-only feature/scoring
git tag v1.2
```

## Lỗi thường gặp

- merge mà không rebase: main có thêm merge commit
- gắn tag trước khi rebase, nên v1.2 trỏ tới commit cũ của nhánh feature

## Tự làm lại

Đóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
