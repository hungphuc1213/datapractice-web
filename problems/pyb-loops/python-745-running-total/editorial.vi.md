## Hướng làm

1. Giữ biến tổng lũy kế.
2. Thêm nó vào list kết quả **sau khi** cộng từng ngày.

## Lời giải mẫu

```python
def running_total(sales):
    result = []
    total = 0
    for s in sales:
        total += s
        result.append(total)
    return result
```

## Lỗi thường gặp

- append trước khi cộng: lệch một ngày và bắt đầu từ 0
- chỉ trả về tổng cuối

## Tự làm lại

Đóng tab này, tự viết lại hàm `running_total` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
