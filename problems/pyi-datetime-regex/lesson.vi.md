# Ngày giờ & biểu thức chính quy

Ngày tháng đến dưới dạng chữ với nhiều định dạng, và thông tin bạn cần thường nằm lẫn trong văn bản tự do (tin nhắn chat, địa chỉ, số điện thoại). Module `datetime` và `re` biến những đoạn chữ đó thành giá trị có thể tính toán.

## 1. Chữ → datetime → chữ

![Đọc và định dạng ngày tháng](/lessons/pyi-datetime-regex/text-datetime-text.svg)

```python
from datetime import datetime, date

d = datetime.strptime("15/03/2026", "%d/%m/%Y")   # đọc
d.strftime("%Y-%m-%d")                             # '2026-03-15'
date.fromisoformat("2026-03-15")                   # chữ ISO → date
```

Mã thường dùng: `%d` ngày, `%m` tháng, `%Y` năm 4 chữ số, `%H:%M` giờ và phút.

## 2. Không bao giờ so sánh ngày dạng chữ

`"03/03/2026" > "28/02/2026"` là `False`: chuỗi so sánh từng ký tự, và `"0" < "2"`. Hãy đọc thành ngày trước rồi mới so sánh. (Chữ ISO `YYYY-MM-DD` tình cờ sắp đúng, nhưng chuyển kiểu vẫn an toàn hơn.)

## 3. timedelta: tính toán với ngày

```python
from datetime import timedelta

due = d + timedelta(days=3)
(delivered - promised).days                  # số ngày nguyên
(reply - opened).total_seconds() / 60        # số phút
```

## 4. Tuần và ngày làm việc

```python
year, week, weekday = date(2026, 1, 1).isocalendar()   # (2026, 1, 4)
f"{year}-W{week:02d}"                                   # '2026-W01'
date(2026, 3, 14).weekday()                             # 5 = thứ Bảy (0 = thứ Hai)
```

Tuần ISO bắt đầu từ thứ Hai và tuần 1 chứa ngày thứ Năm đầu tiên của năm, nên năm ISO có thể khác năm dương lịch quanh dịp năm mới. Để đếm ngày làm việc, đi qua từng ngày bằng `timedelta(days=1)` và bỏ qua cuối tuần, ngày lễ (giữ ngày lễ trong một `set`).

## 5. Biểu thức chính quy (regex)

Regex là một mẫu cho văn bản:

![Các phần của một biểu thức chính quy](/lessons/pyi-datetime-regex/regex-parts.svg)

| Mẫu | Ý nghĩa |
|---|---|
| `\d` / `\D` | một chữ số / một ký tự không phải chữ số |
| `{6}` | đúng 6 lần |
| `+` / `*` | một hoặc nhiều / không hoặc nhiều |
| `\b` | ranh giới từ |
| `[35789]` | một trong các ký tự này |

```python
import re

re.findall(r"\bSS-\d{6}\b", "my parcel SS-482913 is late")   # ['SS-482913']
re.sub(r"\D", "", "+84 912 345 678")                          # '84912345678'
re.fullmatch(r"0[35789]\d{8}", "0912345678")                  # match object (truthy)
```

Viết mẫu dạng raw string `r"..."` để dấu gạch chéo giữ nguyên. Dùng `findall` để trích xuất, `sub` để làm sạch, `fullmatch` để kiểm tra cả giá trị.

## Ghi nhớ

- `strptime` đọc, `strftime` ghi; so sánh datetime, không so sánh chuỗi.
- Trừ hai datetime cho ra `timedelta`.
- `isocalendar()` cho tuần ISO; `weekday()` < 5 nghĩa là thứ Hai-thứ Sáu.
- `re.findall` / `re.sub` / `re.fullmatch` để trích xuất, làm sạch và kiểm tra văn bản.
