## Cách làm

1. `TEXTAFTER(leads!J2,"source=")` bắt đầu ngay sau key, dù key nằm ở đâu.
2. Giá trị kết thúc ở dấu "|" kế tiếp. Nối thêm "|" để chắc chắn luôn có một dấu: `TEXTAFTER(…)&"|"`.
3. `=TEXTBEFORE(TEXTAFTER(leads!J2,"source=")&"|","|")`; làm tương tự cho campaign; kéo xuống.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=leads!A2",
  "B2": "=TEXTBEFORE(TEXTAFTER(leads!J2,\"source=\")&\"|\",\"|\")",
  "C2": "=TEXTBEFORE(TEXTAFTER(leads!J2,\"campaign=\")&\"|\",\"|\")",
  "A3": "=leads!A3",
  "B3": "=TEXTBEFORE(TEXTAFTER(leads!J3,\"source=\")&\"|\",\"|\")",
  "C3": "=TEXTBEFORE(TEXTAFTER(leads!J3,\"campaign=\")&\"|\",\"|\")",
  "A4": "=leads!A4",
  "B4": "=TEXTBEFORE(TEXTAFTER(leads!J4,\"source=\")&\"|\",\"|\")",
  "C4": "=TEXTBEFORE(TEXTAFTER(leads!J4,\"campaign=\")&\"|\",\"|\")",
  "A5": "=leads!A5",
  "B5": "=TEXTBEFORE(TEXTAFTER(leads!J5,\"source=\")&\"|\",\"|\")",
  "C5": "=TEXTBEFORE(TEXTAFTER(leads!J5,\"campaign=\")&\"|\",\"|\")",
  "A6": "=leads!A6",
  "B6": "=TEXTBEFORE(TEXTAFTER(leads!J6,\"source=\")&\"|\",\"|\")",
  "C6": "=TEXTBEFORE(TEXTAFTER(leads!J6,\"campaign=\")&\"|\",\"|\")",
  "A7": "=leads!A7",
  "B7": "=TEXTBEFORE(TEXTAFTER(leads!J7,\"source=\")&\"|\",\"|\")",
  "C7": "=TEXTBEFORE(TEXTAFTER(leads!J7,\"campaign=\")&\"|\",\"|\")",
  "A8": "=leads!A8",
  "B8": "=TEXTBEFORE(TEXTAFTER(leads!J8,\"source=\")&\"|\",\"|\")",
  "C8": "=TEXTBEFORE(TEXTAFTER(leads!J8,\"campaign=\")&\"|\",\"|\")",
  "A9": "=leads!A9",
  "B9": "=TEXTBEFORE(TEXTAFTER(leads!J9,\"source=\")&\"|\",\"|\")",
  "C9": "=TEXTBEFORE(TEXTAFTER(leads!J9,\"campaign=\")&\"|\",\"|\")",
  "A10": "=leads!A10",
  "B10": "=TEXTBEFORE(TEXTAFTER(leads!J10,\"source=\")&\"|\",\"|\")",
  "C10": "=TEXTBEFORE(TEXTAFTER(leads!J10,\"campaign=\")&\"|\",\"|\")",
  "A11": "=leads!A11",
  "B11": "=TEXTBEFORE(TEXTAFTER(leads!J11,\"source=\")&\"|\",\"|\")",
  "C11": "=TEXTBEFORE(TEXTAFTER(leads!J11,\"campaign=\")&\"|\",\"|\")",
  "A12": "=leads!A12",
  "B12": "=TEXTBEFORE(TEXTAFTER(leads!J12,\"source=\")&\"|\",\"|\")",
  "C12": "=TEXTBEFORE(TEXTAFTER(leads!J12,\"campaign=\")&\"|\",\"|\")",
  "A13": "=leads!A13",
  "B13": "=TEXTBEFORE(TEXTAFTER(leads!J13,\"source=\")&\"|\",\"|\")",
  "C13": "=TEXTBEFORE(TEXTAFTER(leads!J13,\"campaign=\")&\"|\",\"|\")",
  "A14": "=leads!A14",
  "B14": "=TEXTBEFORE(TEXTAFTER(leads!J14,\"source=\")&\"|\",\"|\")",
  "C14": "=TEXTBEFORE(TEXTAFTER(leads!J14,\"campaign=\")&\"|\",\"|\")",
  "A15": "=leads!A15",
  "B15": "=TEXTBEFORE(TEXTAFTER(leads!J15,\"source=\")&\"|\",\"|\")",
  "C15": "=TEXTBEFORE(TEXTAFTER(leads!J15,\"campaign=\")&\"|\",\"|\")",
  "A16": "=leads!A16",
  "B16": "=TEXTBEFORE(TEXTAFTER(leads!J16,\"source=\")&\"|\",\"|\")",
  "C16": "=TEXTBEFORE(TEXTAFTER(leads!J16,\"campaign=\")&\"|\",\"|\")"
}
```

## Lỗi thường gặp

- Lấy phần sau dấu "=" đầu tiên -> các key theo thứ tự bất kỳ, phải tìm chính "source="
- Không thêm "|" trước TEXTBEFORE -> khi source là key cuối thì sau nó không có "|" và kết quả là #N/A
- Chỉ dùng TEXTAFTER cho campaign -> các key phía sau ("|medium=…") vẫn dính theo

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
