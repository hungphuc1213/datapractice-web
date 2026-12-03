## Cách làm

1. `VLOOKUP(khóa, bảng, số_thứ_tự_cột, FALSE)` tìm khóa ở cột **đầu tiên** của bảng và trả về giá trị của cột thứ n trên dòng đó.
2. `=VLOOKUP(orders!B2,customers!$A$2:$D$13,2,FALSE)`: khóa = customer_id của đơn, cột 2 = tên.
3. Kéo xuống dòng 21. Thiếu FALSE, VLOOKUP coi danh sách đã sắp xếp và có thể trả về tên của người bên cạnh.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=VLOOKUP(orders!B2,customers!$A$2:$D$13,2,FALSE)",
  "A3": "=orders!A3",
  "B3": "=VLOOKUP(orders!B3,customers!$A$2:$D$13,2,FALSE)",
  "A4": "=orders!A4",
  "B4": "=VLOOKUP(orders!B4,customers!$A$2:$D$13,2,FALSE)",
  "A5": "=orders!A5",
  "B5": "=VLOOKUP(orders!B5,customers!$A$2:$D$13,2,FALSE)",
  "A6": "=orders!A6",
  "B6": "=VLOOKUP(orders!B6,customers!$A$2:$D$13,2,FALSE)",
  "A7": "=orders!A7",
  "B7": "=VLOOKUP(orders!B7,customers!$A$2:$D$13,2,FALSE)",
  "A8": "=orders!A8",
  "B8": "=VLOOKUP(orders!B8,customers!$A$2:$D$13,2,FALSE)",
  "A9": "=orders!A9",
  "B9": "=VLOOKUP(orders!B9,customers!$A$2:$D$13,2,FALSE)",
  "A10": "=orders!A10",
  "B10": "=VLOOKUP(orders!B10,customers!$A$2:$D$13,2,FALSE)",
  "A11": "=orders!A11",
  "B11": "=VLOOKUP(orders!B11,customers!$A$2:$D$13,2,FALSE)",
  "A12": "=orders!A12",
  "B12": "=VLOOKUP(orders!B12,customers!$A$2:$D$13,2,FALSE)",
  "A13": "=orders!A13",
  "B13": "=VLOOKUP(orders!B13,customers!$A$2:$D$13,2,FALSE)",
  "A14": "=orders!A14",
  "B14": "=VLOOKUP(orders!B14,customers!$A$2:$D$13,2,FALSE)",
  "A15": "=orders!A15",
  "B15": "=VLOOKUP(orders!B15,customers!$A$2:$D$13,2,FALSE)",
  "A16": "=orders!A16",
  "B16": "=VLOOKUP(orders!B16,customers!$A$2:$D$13,2,FALSE)",
  "A17": "=orders!A17",
  "B17": "=VLOOKUP(orders!B17,customers!$A$2:$D$13,2,FALSE)",
  "A18": "=orders!A18",
  "B18": "=VLOOKUP(orders!B18,customers!$A$2:$D$13,2,FALSE)",
  "A19": "=orders!A19",
  "B19": "=VLOOKUP(orders!B19,customers!$A$2:$D$13,2,FALSE)",
  "A20": "=orders!A20",
  "B20": "=VLOOKUP(orders!B20,customers!$A$2:$D$13,2,FALSE)",
  "A21": "=orders!A21",
  "B21": "=VLOOKUP(orders!B21,customers!$A$2:$D$13,2,FALSE)"
}
```

## Lỗi thường gặp

- Bỏ FALSE (khớp gần đúng) -> trên danh sách không sắp xếp VLOOKUP trả về sai tên
- Dùng bảng tương đối -> kéo xuống nó trượt thành customers!A3:D14… và mất các khách đầu danh sách (#N/A)
- Trả về cột 3 -> đó là thành phố; tên là cột thứ 2 của bảng

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
