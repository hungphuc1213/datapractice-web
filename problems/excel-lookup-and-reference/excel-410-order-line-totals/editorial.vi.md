## Cách làm

1. B2: `=IFNA(XLOOKUP(orders!C2,products!$A$2:$A$11,products!$D$2:$D$11),0)`
2. Tỷ lệ theo bậc: `VLOOKUP(orders!D2,qty_discounts!$A$2:$B$5,2,TRUE)`.
3. C2: `=ROUND(orders!D2*B2*(1-tỷ_lệ),2)` dùng lại B2. Kéo B2:C2 xuống dòng 21.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IFNA(XLOOKUP(orders!C2,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C2": "=ROUND(orders!D2*B2*(1-VLOOKUP(orders!D2,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A3": "=orders!A3",
  "B3": "=IFNA(XLOOKUP(orders!C3,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C3": "=ROUND(orders!D3*B3*(1-VLOOKUP(orders!D3,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A4": "=orders!A4",
  "B4": "=IFNA(XLOOKUP(orders!C4,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C4": "=ROUND(orders!D4*B4*(1-VLOOKUP(orders!D4,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A5": "=orders!A5",
  "B5": "=IFNA(XLOOKUP(orders!C5,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C5": "=ROUND(orders!D5*B5*(1-VLOOKUP(orders!D5,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A6": "=orders!A6",
  "B6": "=IFNA(XLOOKUP(orders!C6,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C6": "=ROUND(orders!D6*B6*(1-VLOOKUP(orders!D6,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A7": "=orders!A7",
  "B7": "=IFNA(XLOOKUP(orders!C7,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C7": "=ROUND(orders!D7*B7*(1-VLOOKUP(orders!D7,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A8": "=orders!A8",
  "B8": "=IFNA(XLOOKUP(orders!C8,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C8": "=ROUND(orders!D8*B8*(1-VLOOKUP(orders!D8,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A9": "=orders!A9",
  "B9": "=IFNA(XLOOKUP(orders!C9,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C9": "=ROUND(orders!D9*B9*(1-VLOOKUP(orders!D9,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A10": "=orders!A10",
  "B10": "=IFNA(XLOOKUP(orders!C10,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C10": "=ROUND(orders!D10*B10*(1-VLOOKUP(orders!D10,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A11": "=orders!A11",
  "B11": "=IFNA(XLOOKUP(orders!C11,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C11": "=ROUND(orders!D11*B11*(1-VLOOKUP(orders!D11,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A12": "=orders!A12",
  "B12": "=IFNA(XLOOKUP(orders!C12,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C12": "=ROUND(orders!D12*B12*(1-VLOOKUP(orders!D12,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A13": "=orders!A13",
  "B13": "=IFNA(XLOOKUP(orders!C13,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C13": "=ROUND(orders!D13*B13*(1-VLOOKUP(orders!D13,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A14": "=orders!A14",
  "B14": "=IFNA(XLOOKUP(orders!C14,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C14": "=ROUND(orders!D14*B14*(1-VLOOKUP(orders!D14,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A15": "=orders!A15",
  "B15": "=IFNA(XLOOKUP(orders!C15,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C15": "=ROUND(orders!D15*B15*(1-VLOOKUP(orders!D15,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A16": "=orders!A16",
  "B16": "=IFNA(XLOOKUP(orders!C16,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C16": "=ROUND(orders!D16*B16*(1-VLOOKUP(orders!D16,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A17": "=orders!A17",
  "B17": "=IFNA(XLOOKUP(orders!C17,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C17": "=ROUND(orders!D17*B17*(1-VLOOKUP(orders!D17,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A18": "=orders!A18",
  "B18": "=IFNA(XLOOKUP(orders!C18,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C18": "=ROUND(orders!D18*B18*(1-VLOOKUP(orders!D18,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A19": "=orders!A19",
  "B19": "=IFNA(XLOOKUP(orders!C19,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C19": "=ROUND(orders!D19*B19*(1-VLOOKUP(orders!D19,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A20": "=orders!A20",
  "B20": "=IFNA(XLOOKUP(orders!C20,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C20": "=ROUND(orders!D20*B20*(1-VLOOKUP(orders!D20,qty_discounts!$A$2:$B$5,2,TRUE)),2)",
  "A21": "=orders!A21",
  "B21": "=IFNA(XLOOKUP(orders!C21,products!$A$2:$A$11,products!$D$2:$D$11),0)",
  "C21": "=ROUND(orders!D21*B21*(1-VLOOKUP(orders!D21,qty_discounts!$A$2:$B$5,2,TRUE)),2)"
}
```

## Lỗi thường gặp

- Không bắt #N/A -> sản phẩm ngừng bán phải có giá 0
- Tra bậc với FALSE -> số lượng nằm giữa hai ngưỡng trả về #N/A
- Lấy thành tiền trừ đi tỷ lệ (qty × giá − 0.05) -> chiết khấu phải nhân: × (1 − tỷ lệ)

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
