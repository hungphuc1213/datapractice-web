## Cách làm

1. Với TRUE, VLOOKUP đi dọc một danh sách **sắp tăng dần** và dừng ở giá trị cuối cùng <= khóa.
2. `=VLOOKUP(orders!D2,qty_discounts!$A$2:$B$5,2,TRUE)`: 7 đơn vị với các ngưỡng 1 / 5 / 10 / 20 -> bậc 5.
3. Kéo xuống. Cách viết bằng XLOOKUP là `XLOOKUP(sl, ngưỡng, mức_giảm, , -1)` (khớp chính xác hoặc nhỏ hơn kế tiếp).

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=VLOOKUP(orders!D2,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A3": "=orders!A3",
  "B3": "=VLOOKUP(orders!D3,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A4": "=orders!A4",
  "B4": "=VLOOKUP(orders!D4,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A5": "=orders!A5",
  "B5": "=VLOOKUP(orders!D5,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A6": "=orders!A6",
  "B6": "=VLOOKUP(orders!D6,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A7": "=orders!A7",
  "B7": "=VLOOKUP(orders!D7,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A8": "=orders!A8",
  "B8": "=VLOOKUP(orders!D8,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A9": "=orders!A9",
  "B9": "=VLOOKUP(orders!D9,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A10": "=orders!A10",
  "B10": "=VLOOKUP(orders!D10,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A11": "=orders!A11",
  "B11": "=VLOOKUP(orders!D11,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A12": "=orders!A12",
  "B12": "=VLOOKUP(orders!D12,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A13": "=orders!A13",
  "B13": "=VLOOKUP(orders!D13,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A14": "=orders!A14",
  "B14": "=VLOOKUP(orders!D14,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A15": "=orders!A15",
  "B15": "=VLOOKUP(orders!D15,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A16": "=orders!A16",
  "B16": "=VLOOKUP(orders!D16,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A17": "=orders!A17",
  "B17": "=VLOOKUP(orders!D17,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A18": "=orders!A18",
  "B18": "=VLOOKUP(orders!D18,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A19": "=orders!A19",
  "B19": "=VLOOKUP(orders!D19,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A20": "=orders!A20",
  "B20": "=VLOOKUP(orders!D20,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A21": "=orders!A21",
  "B21": "=VLOOKUP(orders!D21,qty_discounts!$A$2:$B$5,2,TRUE)"
}
```

## Lỗi thường gặp

- Dùng FALSE (khớp chính xác) -> số lượng không trùng đúng ngưỡng trả về #N/A
- Lấy ngưỡng lớn hơn kế tiếp (XLOOKUP match_mode 1) -> một bậc bắt đầu TỪ ngưỡng của nó, phải lấy ngưỡng lớn nhất <= số lượng
- Dùng bảng tương đối -> kéo xuống nó trượt khỏi bảng bậc

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
