## Hướng làm

1. Khi khóa đã có, cộng 1 vào giá trị (`+= 1`).
2. Nếu chưa có, tạo với giá trị 1.

## Lời giải mẫu

```python
def count_items(items):
    counts = {}
    for it in items:
        if it in counts:
            counts[it] += 1
        else:
            counts[it] = 1
    return counts
```

## Lỗi thường gặp

- `counts[it] = 1` ghi đè số lượng thay vì cộng thêm 1

## Tự làm lại

Đóng tab này, tự viết lại hàm `count_items` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
