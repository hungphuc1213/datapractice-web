## Hướng làm

1. `return` kết thúc hàm ngay lập tức.
2. Đưa nó ra sau vòng lặp (cùng thụt lề với `for`).

## Lời giải mẫu

```python
def team_sales(reps):
    total = 0
    for r in reps:
        total += r["actual"]
    return total
```

## Lỗi thường gặp

- `return` nằm trong vòng lặp: hàm dừng sau nhân viên đầu tiên

## Tự làm lại

Đóng tab này, tự viết lại hàm `team_sales` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
