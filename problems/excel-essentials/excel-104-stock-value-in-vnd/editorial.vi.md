## Cách làm

1. `B2`: `=products!F2*products!D2` (số lượng × giá vốn).
2. `C2`: dùng lại `B2` thay vì tính lại: `=ROUND(B2*settings!$B$2,-3)`. Số chữ số âm làm tròn về bên trái dấu thập phân (-3 = hàng nghìn).
3. Kéo `A2:C2` xuống dòng 11.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=products!A2",
  "B2": "=products!F2*products!D2",
  "C2": "=ROUND(B2*settings!$B$2,-3)",
  "A3": "=products!A3",
  "B3": "=products!F3*products!D3",
  "C3": "=ROUND(B3*settings!$B$2,-3)",
  "A4": "=products!A4",
  "B4": "=products!F4*products!D4",
  "C4": "=ROUND(B4*settings!$B$2,-3)",
  "A5": "=products!A5",
  "B5": "=products!F5*products!D5",
  "C5": "=ROUND(B5*settings!$B$2,-3)",
  "A6": "=products!A6",
  "B6": "=products!F6*products!D6",
  "C6": "=ROUND(B6*settings!$B$2,-3)",
  "A7": "=products!A7",
  "B7": "=products!F7*products!D7",
  "C7": "=ROUND(B7*settings!$B$2,-3)",
  "A8": "=products!A8",
  "B8": "=products!F8*products!D8",
  "C8": "=ROUND(B8*settings!$B$2,-3)",
  "A9": "=products!A9",
  "B9": "=products!F9*products!D9",
  "C9": "=ROUND(B9*settings!$B$2,-3)",
  "A10": "=products!A10",
  "B10": "=products!F10*products!D10",
  "C10": "=ROUND(B10*settings!$B$2,-3)",
  "A11": "=products!A11",
  "B11": "=products!F11*products!D11",
  "C11": "=ROUND(B11*settings!$B$2,-3)"
}
```

## Lỗi thường gặp

- Định giá tồn kho theo giá bán (unit_price) -> tồn kho phải tính theo giá vốn
- Viết settings!B2 không có $ -> từ dòng 3 ô tỷ giá trống nên giá trị VND bằng 0
- Làm tròn bằng ROUND(..., 0) -> đề yêu cầu làm tròn tới hàng nghìn: ROUND(..., -3)

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
