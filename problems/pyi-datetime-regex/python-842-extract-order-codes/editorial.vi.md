## Hướng làm

1. `\d{6}` = đúng sáu chữ số; `\b` = ranh giới từ để 7 chữ số không khớp.
2. `re.findall(mẫu, chuỗi)` trả về mọi kết quả khớp.

## Lời giải mẫu

```python
import re


def order_codes(messages):
    codes = []
    for m in messages:
        codes.extend(re.findall(r"\bSS-\d{6}\b", m))
    return codes
```

## Lỗi thường gặp

- chấp nhận số chữ số bất kỳ (\d+)
- dùng re.IGNORECASE: chấp nhận cả 'ss-123456'

## Tự làm lại

Đóng tab này, tự viết lại hàm `order_codes` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
