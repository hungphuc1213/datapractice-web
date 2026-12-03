## Hướng làm

1. Làm sạch từng bước: strip, bỏ đơn vị, bỏ `.00`, bỏ dấu phân cách.
2. `try: int(s)` / `except ValueError: None`.

## Lời giải mẫu

```python
def parse_amount(text):
    s = text.strip().replace("VND", "").replace("đ", "").strip()
    if s.endswith(".00"):
        s = s[:-3]
    s = s.replace(".", "").replace(",", "")
    try:
        return int(s)
    except ValueError:
        return None


def parse_amounts(texts):
    return [parse_amount(t) for t in texts]
```

## Lỗi thường gặp

- bỏ '.' trước khi xử lý '.00': '99,000.00' thành 9900000
- trả về 0 cho chuỗi không phải số

## Tự làm lại

Đóng tab này, tự viết lại hàm `parse_amounts` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
