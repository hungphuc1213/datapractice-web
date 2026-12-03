## Cách làm

1. Điều kiện ngoài: đơn có trễ không? `=IF(orders!G2="Late", …, 0)`.
2. Điều kiện trong, chỉ cho đơn trễ: `IF(orders!B2="Gold",10,5)`.
3. Ghép lại: `=IF(orders!G2="Late",IF(orders!B2="Gold",10,5),0)`, rồi kéo xuống.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IF(orders!G2=\"Late\",IF(orders!B2=\"Gold\",10,5),0)",
  "A3": "=orders!A3",
  "B3": "=IF(orders!G3=\"Late\",IF(orders!B3=\"Gold\",10,5),0)",
  "A4": "=orders!A4",
  "B4": "=IF(orders!G4=\"Late\",IF(orders!B4=\"Gold\",10,5),0)",
  "A5": "=orders!A5",
  "B5": "=IF(orders!G5=\"Late\",IF(orders!B5=\"Gold\",10,5),0)",
  "A6": "=orders!A6",
  "B6": "=IF(orders!G6=\"Late\",IF(orders!B6=\"Gold\",10,5),0)",
  "A7": "=orders!A7",
  "B7": "=IF(orders!G7=\"Late\",IF(orders!B7=\"Gold\",10,5),0)",
  "A8": "=orders!A8",
  "B8": "=IF(orders!G8=\"Late\",IF(orders!B8=\"Gold\",10,5),0)",
  "A9": "=orders!A9",
  "B9": "=IF(orders!G9=\"Late\",IF(orders!B9=\"Gold\",10,5),0)",
  "A10": "=orders!A10",
  "B10": "=IF(orders!G10=\"Late\",IF(orders!B10=\"Gold\",10,5),0)",
  "A11": "=orders!A11",
  "B11": "=IF(orders!G11=\"Late\",IF(orders!B11=\"Gold\",10,5),0)",
  "A12": "=orders!A12",
  "B12": "=IF(orders!G12=\"Late\",IF(orders!B12=\"Gold\",10,5),0)",
  "A13": "=orders!A13",
  "B13": "=IF(orders!G13=\"Late\",IF(orders!B13=\"Gold\",10,5),0)"
}
```

## Lỗi thường gặp

- Tặng voucher cho mọi đơn -> chỉ đơn trễ mới được bù
- Đổi chỗ hai mức -> khách Gold được 10, các hạng khác 5
- Kiểm tra status <> "Delivered" -> đơn bị hủy không phải giao trễ nên không được gì

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
