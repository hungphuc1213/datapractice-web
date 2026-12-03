## Hướng làm

1. `int('120')` biến chuỗi thành số 120.
2. Chuyển từng đối số trước, rồi mới cộng.

## Lời giải mẫu

```python
def add_text_numbers(a, b):
    return int(a) + int(b)
```

## Lỗi thường gặp

- cộng hai chuỗi: '120' + '35' = '12035' (nối chuỗi)
- chuyển kiểu sau khi nối: int('120' + '35') = 12035

## Tự làm lại

Đóng tab này, tự viết lại hàm `add_text_numbers` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
