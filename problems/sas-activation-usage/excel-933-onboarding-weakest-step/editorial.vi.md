## Cách làm

1. Tính ba tỷ lệ theo từng bước.
2. `MATCH(MIN(…), …, 0)` tìm vị trí, `INDEX` đổi vị trí thành tên.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=weeks!A2",
  "B2": "=weeks!C2/weeks!B2",
  "C2": "=weeks!D2/weeks!C2",
  "D2": "=weeks!E2/weeks!D2",
  "E2": "=weeks!E2/weeks!B2",
  "F2": "=INDEX({\"Create project\",\"Invite team\",\"Come back\"},MATCH(MIN(B2:D2),B2:D2,0))",
  "A3": "=weeks!A3",
  "B3": "=weeks!C3/weeks!B3",
  "C3": "=weeks!D3/weeks!C3",
  "D3": "=weeks!E3/weeks!D3",
  "E3": "=weeks!E3/weeks!B3",
  "F3": "=INDEX({\"Create project\",\"Invite team\",\"Come back\"},MATCH(MIN(B3:D3),B3:D3,0))",
  "A4": "=weeks!A4",
  "B4": "=weeks!C4/weeks!B4",
  "C4": "=weeks!D4/weeks!C4",
  "D4": "=weeks!E4/weeks!D4",
  "E4": "=weeks!E4/weeks!B4",
  "F4": "=INDEX({\"Create project\",\"Invite team\",\"Come back\"},MATCH(MIN(B4:D4),B4:D4,0))",
  "A5": "=weeks!A5",
  "B5": "=weeks!C5/weeks!B5",
  "C5": "=weeks!D5/weeks!C5",
  "D5": "=weeks!E5/weeks!D5",
  "E5": "=weeks!E5/weeks!B5",
  "F5": "=INDEX({\"Create project\",\"Invite team\",\"Come back\"},MATCH(MIN(B5:D5),B5:D5,0))",
  "A6": "=weeks!A6",
  "B6": "=weeks!C6/weeks!B6",
  "C6": "=weeks!D6/weeks!C6",
  "D6": "=weeks!E6/weeks!D6",
  "E6": "=weeks!E6/weeks!B6",
  "F6": "=INDEX({\"Create project\",\"Invite team\",\"Come back\"},MATCH(MIN(B6:D6),B6:D6,0))",
  "A7": "=weeks!A7",
  "B7": "=weeks!C7/weeks!B7",
  "C7": "=weeks!D7/weeks!C7",
  "D7": "=weeks!E7/weeks!D7",
  "E7": "=weeks!E7/weeks!B7",
  "F7": "=INDEX({\"Create project\",\"Invite team\",\"Come back\"},MATCH(MIN(B7:D7),B7:D7,0))"
}
```

## Lỗi thường gặp

- Chia mọi bước cho số đăng ký: bước cuối luôn trông yếu nhất
- Lấy trung bình ba tỷ lệ từng bước
- Luôn ghi bước cuối mà không tìm tỷ lệ nhỏ nhất

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
