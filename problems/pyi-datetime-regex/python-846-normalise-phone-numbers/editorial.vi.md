## Hướng làm

1. `\D` khớp mọi ký tự không phải chữ số.
2. `re.fullmatch` kiểm toàn bộ chuỗi khớp mẫu.

## Lời giải mẫu

```python
import re


def normalise(phone):
    digits = re.sub(r"\D", "", phone)
    if digits.startswith("84"):
        digits = "0" + digits[2:]
    if re.fullmatch(r"0[35789]\d{8}", digits):
        return digits
    return None


def normalise_phones(phones):
    return [normalise(p) for p in phones]
```

## Lỗi thường gặp

- không kiểm đầu số 03/05/07/08/09
- giữ mã quốc gia 84 (11 chữ số bị loại)

## Tự làm lại

Đóng tab này, tự viết lại hàm `normalise_phones` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
