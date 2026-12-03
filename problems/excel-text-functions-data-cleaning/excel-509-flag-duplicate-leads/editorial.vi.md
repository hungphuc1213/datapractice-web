## Cách làm

1. `COUNTIF(vùng, giá_trị)` đếm các ô khớp (không phân biệt hoa thường).
2. **Vùng mở rộng** `leads!$C$2:C2` dài thêm một dòng mỗi lần kéo xuống: dòng 5 đếm C2:C5.
3. `=COUNTIF(leads!$C$2:C2,leads!C2)` rồi `=IF(B2>1,"Duplicate","Unique")`; kéo xuống dòng 16.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=leads!A2",
  "B2": "=COUNTIF(leads!$C$2:C2,leads!C2)",
  "C2": "=IF(B2>1,\"Duplicate\",\"Unique\")",
  "A3": "=leads!A3",
  "B3": "=COUNTIF(leads!$C$2:C3,leads!C3)",
  "C3": "=IF(B3>1,\"Duplicate\",\"Unique\")",
  "A4": "=leads!A4",
  "B4": "=COUNTIF(leads!$C$2:C4,leads!C4)",
  "C4": "=IF(B4>1,\"Duplicate\",\"Unique\")",
  "A5": "=leads!A5",
  "B5": "=COUNTIF(leads!$C$2:C5,leads!C5)",
  "C5": "=IF(B5>1,\"Duplicate\",\"Unique\")",
  "A6": "=leads!A6",
  "B6": "=COUNTIF(leads!$C$2:C6,leads!C6)",
  "C6": "=IF(B6>1,\"Duplicate\",\"Unique\")",
  "A7": "=leads!A7",
  "B7": "=COUNTIF(leads!$C$2:C7,leads!C7)",
  "C7": "=IF(B7>1,\"Duplicate\",\"Unique\")",
  "A8": "=leads!A8",
  "B8": "=COUNTIF(leads!$C$2:C8,leads!C8)",
  "C8": "=IF(B8>1,\"Duplicate\",\"Unique\")",
  "A9": "=leads!A9",
  "B9": "=COUNTIF(leads!$C$2:C9,leads!C9)",
  "C9": "=IF(B9>1,\"Duplicate\",\"Unique\")",
  "A10": "=leads!A10",
  "B10": "=COUNTIF(leads!$C$2:C10,leads!C10)",
  "C10": "=IF(B10>1,\"Duplicate\",\"Unique\")",
  "A11": "=leads!A11",
  "B11": "=COUNTIF(leads!$C$2:C11,leads!C11)",
  "C11": "=IF(B11>1,\"Duplicate\",\"Unique\")",
  "A12": "=leads!A12",
  "B12": "=COUNTIF(leads!$C$2:C12,leads!C12)",
  "C12": "=IF(B12>1,\"Duplicate\",\"Unique\")",
  "A13": "=leads!A13",
  "B13": "=COUNTIF(leads!$C$2:C13,leads!C13)",
  "C13": "=IF(B13>1,\"Duplicate\",\"Unique\")",
  "A14": "=leads!A14",
  "B14": "=COUNTIF(leads!$C$2:C14,leads!C14)",
  "C14": "=IF(B14>1,\"Duplicate\",\"Unique\")",
  "A15": "=leads!A15",
  "B15": "=COUNTIF(leads!$C$2:C15,leads!C15)",
  "C15": "=IF(B15>1,\"Duplicate\",\"Unique\")",
  "A16": "=leads!A16",
  "B16": "=COUNTIF(leads!$C$2:C16,leads!C16)",
  "C16": "=IF(B16>1,\"Duplicate\",\"Unique\")"
}
```

## Lỗi thường gặp

- Đếm trên cả cột -> lần nhập ĐẦU TIÊN của email lặp cũng bị đếm 2; chỉ đếm các dòng tới dòng hiện tại
- Viết C2:C2 không có $ -> kéo xuống vùng thành C3:C3, C4:C4… và chỉ đếm chính nó
- Dùng >= 1 -> dòng nào cũng xuất hiện ít nhất 1 lần nên lead nào cũng thành trùng

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
