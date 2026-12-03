## Hướng làm

1. Mẫu tích lũy: `total = 0`, rồi `total += s` cho từng phần tử.

## Lời giải mẫu

```python
def total_sales(sales):
    total = 0
    for s in sales:
        total += s
    return total
```

## Lỗi thường gặp

- đặt total = 0 trong vòng lặp: chỉ còn ngày cuối
- duyệt sales[1:]: thiếu ngày đầu tiên

## Tự làm lại

Đóng tab này, tự viết lại hàm `total_sales` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
