## Hướng làm

1. Gom giá trị vào list; `yield` khi đủ và bắt đầu list mới.
2. Sau vòng lặp, yield phần còn lại (nếu có).

## Lời giải mẫu

```python
def batches(values, size):
    batch = []
    for v in values:
        batch.append(v)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch
```

## Lỗi thường gặp

- quên lô cuối ngắn hơn
- trượt từng giá trị một (cửa sổ thay vì lô)

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_batches` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
