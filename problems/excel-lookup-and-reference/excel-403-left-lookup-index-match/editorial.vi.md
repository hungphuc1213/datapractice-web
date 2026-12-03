## Cách làm

1. VLOOKUP chỉ trả về được các cột bên phải khóa. INDEX/MATCH không bị giới hạn đó.
2. `MATCH(tickets!B2,customers!$B$2:$B$13,0)` cho vị trí của tên trong danh sách (1, 2, 3…).
3. `INDEX(customers!$A$2:$A$13, vị_trí)` trả về mã ở vị trí đó: `=INDEX(customers!$A$2:$A$13,MATCH(tickets!B2,customers!$B$2:$B$13,0))`.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=tickets!A2",
  "B2": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B2,customers!$B$2:$B$13,0))",
  "A3": "=tickets!A3",
  "B3": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B3,customers!$B$2:$B$13,0))",
  "A4": "=tickets!A4",
  "B4": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B4,customers!$B$2:$B$13,0))",
  "A5": "=tickets!A5",
  "B5": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B5,customers!$B$2:$B$13,0))",
  "A6": "=tickets!A6",
  "B6": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B6,customers!$B$2:$B$13,0))",
  "A7": "=tickets!A7",
  "B7": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B7,customers!$B$2:$B$13,0))",
  "A8": "=tickets!A8",
  "B8": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B8,customers!$B$2:$B$13,0))",
  "A9": "=tickets!A9",
  "B9": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B9,customers!$B$2:$B$13,0))",
  "A10": "=tickets!A10",
  "B10": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B10,customers!$B$2:$B$13,0))",
  "A11": "=tickets!A11",
  "B11": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B11,customers!$B$2:$B$13,0))"
}
```

## Lỗi thường gặp

- INDEX đọc cột tên -> trả về chính cái tên vừa tìm; mã khách nằm ở customers!A
- MATCH tìm trong customers!B1:B13 (gồm cả tiêu đề) còn INDEX bắt đầu từ dòng 2 -> mọi mã lệch một dòng
- Dùng vùng tương đối -> kéo xuống chúng bị trượt và mất các khách đầu danh sách

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
