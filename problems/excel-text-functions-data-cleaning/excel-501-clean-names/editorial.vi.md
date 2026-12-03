## Cách làm

1. `TRIM` bỏ khoảng trắng đầu/cuối và gộp nhiều khoảng trắng thành một; `PROPER` viết hoa chữ đầu mỗi từ: `=PROPER(TRIM(leads!B2))`.
2. `FIND(" ", B2)` là vị trí khoảng trắng đầu tiên; tên là phần `LEFT` trước nó (vì vậy có `-1`).
3. Xây cột C trên cột B (đã sạch), rồi kéo cả hai xuống dòng 16.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=leads!A2",
  "B2": "=PROPER(TRIM(leads!B2))",
  "C2": "=LEFT(B2,FIND(\" \",B2)-1)",
  "A3": "=leads!A3",
  "B3": "=PROPER(TRIM(leads!B3))",
  "C3": "=LEFT(B3,FIND(\" \",B3)-1)",
  "A4": "=leads!A4",
  "B4": "=PROPER(TRIM(leads!B4))",
  "C4": "=LEFT(B4,FIND(\" \",B4)-1)",
  "A5": "=leads!A5",
  "B5": "=PROPER(TRIM(leads!B5))",
  "C5": "=LEFT(B5,FIND(\" \",B5)-1)",
  "A6": "=leads!A6",
  "B6": "=PROPER(TRIM(leads!B6))",
  "C6": "=LEFT(B6,FIND(\" \",B6)-1)",
  "A7": "=leads!A7",
  "B7": "=PROPER(TRIM(leads!B7))",
  "C7": "=LEFT(B7,FIND(\" \",B7)-1)",
  "A8": "=leads!A8",
  "B8": "=PROPER(TRIM(leads!B8))",
  "C8": "=LEFT(B8,FIND(\" \",B8)-1)",
  "A9": "=leads!A9",
  "B9": "=PROPER(TRIM(leads!B9))",
  "C9": "=LEFT(B9,FIND(\" \",B9)-1)",
  "A10": "=leads!A10",
  "B10": "=PROPER(TRIM(leads!B10))",
  "C10": "=LEFT(B10,FIND(\" \",B10)-1)",
  "A11": "=leads!A11",
  "B11": "=PROPER(TRIM(leads!B11))",
  "C11": "=LEFT(B11,FIND(\" \",B11)-1)",
  "A12": "=leads!A12",
  "B12": "=PROPER(TRIM(leads!B12))",
  "C12": "=LEFT(B12,FIND(\" \",B12)-1)",
  "A13": "=leads!A13",
  "B13": "=PROPER(TRIM(leads!B13))",
  "C13": "=LEFT(B13,FIND(\" \",B13)-1)",
  "A14": "=leads!A14",
  "B14": "=PROPER(TRIM(leads!B14))",
  "C14": "=LEFT(B14,FIND(\" \",B14)-1)",
  "A15": "=leads!A15",
  "B15": "=PROPER(TRIM(leads!B15))",
  "C15": "=LEFT(B15,FIND(\" \",B15)-1)",
  "A16": "=leads!A16",
  "B16": "=PROPER(TRIM(leads!B16))",
  "C16": "=LEFT(B16,FIND(\" \",B16)-1)"
}
```

## Lỗi thường gặp

- Không TRIM -> khoảng trắng kép giữa tên vẫn còn
- Dùng UPPER -> tên chỉ viết hoa chữ cái đầu (PROPER)
- Lấy tên từ chữ gốc -> khoảng trắng đầu và chữ thường quay lại; hãy dùng tên đã làm sạch ở cột B

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
