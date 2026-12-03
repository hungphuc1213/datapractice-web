## Cách làm

1. Bỏ đơn vị và dấu phân cách: `SUBSTITUTE(SUBSTITUTE(leads!F2," USD",""),",","")` -> "1250.50" (vẫn là chữ).
2. `VALUE(…)` đổi chuỗi đó thành số 1250.5.
3. `=IF(leads!F2="",0,VALUE(…))`, rồi kéo xuống. Kiểm tra bằng `=SUM(B2:B16)` xem giờ đã cộng được chưa.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=leads!A2",
  "B2": "=IF(leads!F2=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F2,\" USD\",\"\"),\",\",\"\")))",
  "A3": "=leads!A3",
  "B3": "=IF(leads!F3=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F3,\" USD\",\"\"),\",\",\"\")))",
  "A4": "=leads!A4",
  "B4": "=IF(leads!F4=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F4,\" USD\",\"\"),\",\",\"\")))",
  "A5": "=leads!A5",
  "B5": "=IF(leads!F5=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F5,\" USD\",\"\"),\",\",\"\")))",
  "A6": "=leads!A6",
  "B6": "=IF(leads!F6=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F6,\" USD\",\"\"),\",\",\"\")))",
  "A7": "=leads!A7",
  "B7": "=IF(leads!F7=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F7,\" USD\",\"\"),\",\",\"\")))",
  "A8": "=leads!A8",
  "B8": "=IF(leads!F8=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F8,\" USD\",\"\"),\",\",\"\")))",
  "A9": "=leads!A9",
  "B9": "=IF(leads!F9=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F9,\" USD\",\"\"),\",\",\"\")))",
  "A10": "=leads!A10",
  "B10": "=IF(leads!F10=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F10,\" USD\",\"\"),\",\",\"\")))",
  "A11": "=leads!A11",
  "B11": "=IF(leads!F11=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F11,\" USD\",\"\"),\",\",\"\")))",
  "A12": "=leads!A12",
  "B12": "=IF(leads!F12=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F12,\" USD\",\"\"),\",\",\"\")))",
  "A13": "=leads!A13",
  "B13": "=IF(leads!F13=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F13,\" USD\",\"\"),\",\",\"\")))",
  "A14": "=leads!A14",
  "B14": "=IF(leads!F14=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F14,\" USD\",\"\"),\",\",\"\")))",
  "A15": "=leads!A15",
  "B15": "=IF(leads!F15=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F15,\" USD\",\"\"),\",\",\"\")))",
  "A16": "=leads!A16",
  "B16": "=IF(leads!F16=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F16,\" USD\",\"\"),\",\",\"\")))"
}
```

## Lỗi thường gặp

- Bỏ chữ nhưng không chuyển đổi -> kết quả vẫn là chữ, SUM bỏ qua nó
- Giữ " USD" -> VALUE không đọc được số có đơn vị phía sau (#VALUE!)
- Không xử lý ô trống -> VALUE của chuỗi rỗng bị lỗi; giá trị chưa biết là 0

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
