## Cách làm

1. Lồng SUBSTITUTE: lớp trong bỏ khoảng trắng, lớp kế bỏ gạch ngang, lớp ngoài bỏ dấu chấm: `=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D2," ",""),"-",""),".","")`.
2. `LEFT(B2,3)="+84"` kiểm tra tiền tố; `MID(B2,4,20)` là mọi thứ từ ký tự thứ 4.
3. `=IF(LEFT(B2,3)="+84","0"&MID(B2,4,20),B2)`; kéo B2:C2 xuống.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=leads!A2",
  "B2": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D2,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C2": "=IF(LEFT(B2,3)=\"+84\",\"0\"&MID(B2,4,20),B2)",
  "A3": "=leads!A3",
  "B3": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D3,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C3": "=IF(LEFT(B3,3)=\"+84\",\"0\"&MID(B3,4,20),B3)",
  "A4": "=leads!A4",
  "B4": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D4,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C4": "=IF(LEFT(B4,3)=\"+84\",\"0\"&MID(B4,4,20),B4)",
  "A5": "=leads!A5",
  "B5": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D5,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C5": "=IF(LEFT(B5,3)=\"+84\",\"0\"&MID(B5,4,20),B5)",
  "A6": "=leads!A6",
  "B6": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D6,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C6": "=IF(LEFT(B6,3)=\"+84\",\"0\"&MID(B6,4,20),B6)",
  "A7": "=leads!A7",
  "B7": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D7,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C7": "=IF(LEFT(B7,3)=\"+84\",\"0\"&MID(B7,4,20),B7)",
  "A8": "=leads!A8",
  "B8": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D8,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C8": "=IF(LEFT(B8,3)=\"+84\",\"0\"&MID(B8,4,20),B8)",
  "A9": "=leads!A9",
  "B9": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D9,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C9": "=IF(LEFT(B9,3)=\"+84\",\"0\"&MID(B9,4,20),B9)",
  "A10": "=leads!A10",
  "B10": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D10,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C10": "=IF(LEFT(B10,3)=\"+84\",\"0\"&MID(B10,4,20),B10)",
  "A11": "=leads!A11",
  "B11": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D11,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C11": "=IF(LEFT(B11,3)=\"+84\",\"0\"&MID(B11,4,20),B11)",
  "A12": "=leads!A12",
  "B12": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D12,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C12": "=IF(LEFT(B12,3)=\"+84\",\"0\"&MID(B12,4,20),B12)",
  "A13": "=leads!A13",
  "B13": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D13,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C13": "=IF(LEFT(B13,3)=\"+84\",\"0\"&MID(B13,4,20),B13)",
  "A14": "=leads!A14",
  "B14": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D14,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C14": "=IF(LEFT(B14,3)=\"+84\",\"0\"&MID(B14,4,20),B14)",
  "A15": "=leads!A15",
  "B15": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D15,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C15": "=IF(LEFT(B15,3)=\"+84\",\"0\"&MID(B15,4,20),B15)",
  "A16": "=leads!A16",
  "B16": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D16,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C16": "=IF(LEFT(B16,3)=\"+84\",\"0\"&MID(B16,4,20),B16)"
}
```

## Lỗi thường gặp

- Bỏ gạch ngang và dấu chấm nhưng không bỏ khoảng trắng
- Chỉ bỏ khoảng trắng và gạch ngang -> số gõ bằng dấu chấm vẫn còn dấu chấm
- Giữ +84 -> định dạng nội địa bắt đầu bằng 0

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
