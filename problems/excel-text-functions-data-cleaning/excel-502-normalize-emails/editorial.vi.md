## Cách làm

1. `SUBSTITUTE(chuỗi, cũ, mới)` thay mọi lần xuất hiện: `SUBSTITUTE(leads!C2," ","")` xóa mọi khoảng trắng.
2. `=LOWER(SUBSTITUTE(leads!C2," ",""))` (ở đây thứ tự không quan trọng).
3. `TEXTAFTER(B2,"@")` trả về phần sau dấu @ đầu tiên. Kéo B2:C2 xuống.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=leads!A2",
  "B2": "=LOWER(SUBSTITUTE(leads!C2,\" \",\"\"))",
  "C2": "=TEXTAFTER(B2,\"@\")",
  "A3": "=leads!A3",
  "B3": "=LOWER(SUBSTITUTE(leads!C3,\" \",\"\"))",
  "C3": "=TEXTAFTER(B3,\"@\")",
  "A4": "=leads!A4",
  "B4": "=LOWER(SUBSTITUTE(leads!C4,\" \",\"\"))",
  "C4": "=TEXTAFTER(B4,\"@\")",
  "A5": "=leads!A5",
  "B5": "=LOWER(SUBSTITUTE(leads!C5,\" \",\"\"))",
  "C5": "=TEXTAFTER(B5,\"@\")",
  "A6": "=leads!A6",
  "B6": "=LOWER(SUBSTITUTE(leads!C6,\" \",\"\"))",
  "C6": "=TEXTAFTER(B6,\"@\")",
  "A7": "=leads!A7",
  "B7": "=LOWER(SUBSTITUTE(leads!C7,\" \",\"\"))",
  "C7": "=TEXTAFTER(B7,\"@\")",
  "A8": "=leads!A8",
  "B8": "=LOWER(SUBSTITUTE(leads!C8,\" \",\"\"))",
  "C8": "=TEXTAFTER(B8,\"@\")",
  "A9": "=leads!A9",
  "B9": "=LOWER(SUBSTITUTE(leads!C9,\" \",\"\"))",
  "C9": "=TEXTAFTER(B9,\"@\")",
  "A10": "=leads!A10",
  "B10": "=LOWER(SUBSTITUTE(leads!C10,\" \",\"\"))",
  "C10": "=TEXTAFTER(B10,\"@\")",
  "A11": "=leads!A11",
  "B11": "=LOWER(SUBSTITUTE(leads!C11,\" \",\"\"))",
  "C11": "=TEXTAFTER(B11,\"@\")",
  "A12": "=leads!A12",
  "B12": "=LOWER(SUBSTITUTE(leads!C12,\" \",\"\"))",
  "C12": "=TEXTAFTER(B12,\"@\")",
  "A13": "=leads!A13",
  "B13": "=LOWER(SUBSTITUTE(leads!C13,\" \",\"\"))",
  "C13": "=TEXTAFTER(B13,\"@\")",
  "A14": "=leads!A14",
  "B14": "=LOWER(SUBSTITUTE(leads!C14,\" \",\"\"))",
  "C14": "=TEXTAFTER(B14,\"@\")",
  "A15": "=leads!A15",
  "B15": "=LOWER(SUBSTITUTE(leads!C15,\" \",\"\"))",
  "C15": "=TEXTAFTER(B15,\"@\")",
  "A16": "=leads!A16",
  "B16": "=LOWER(SUBSTITUTE(leads!C16,\" \",\"\"))",
  "C16": "=TEXTAFTER(B16,\"@\")"
}
```

## Lỗi thường gặp

- Không chuyển chữ thường -> email phải ở dạng chữ thường để so sánh
- Dùng TRIM -> TRIM vẫn giữ khoảng trắng trước hoặc sau @; phải bỏ mọi khoảng trắng (SUBSTITUTE)
- Dùng TEXTBEFORE -> đó là tên người dùng; tên miền nằm sau @

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
