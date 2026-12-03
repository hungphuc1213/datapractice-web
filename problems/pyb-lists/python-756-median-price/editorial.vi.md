## Hướng làm

1. Sắp xếp trước.
2. Dùng `n // 2` cho vị trí giữa; kiểm `n % 2` để biết chẵn / lẻ.

## Lời giải mẫu

```python
def median_price(prices):
    s = sorted(prices)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2
```

## Lỗi thường gặp

- lấy phần tử giữa của list chưa sắp xếp
- khi số lượng chẵn chỉ trả về s[n // 2]

## Tự làm lại

Đóng tab này, tự viết lại hàm `median_price` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
