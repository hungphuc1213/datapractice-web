## Cách làm

1. Viết ra hai tình huống: có và không có khuyến mãi. Phần chênh lệch là kết quả.
2. Khách baseline cũng được giảm giá: đó là chi phí ẩn.
3. Số lượng phải là số nguyên: dùng `ROUNDUP(…,0)`.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=promos!A2",
  "B2": "=promos!C2-promos!B2",
  "C2": "=promos!C2*(promos!E2-promos!F2)-promos!B2*(promos!D2-promos!F2)-promos!G2",
  "D2": "=ROUNDUP((promos!B2*(promos!D2-promos!F2)+promos!G2)/(promos!E2-promos!F2),0)",
  "E2": "=IF(promos!C2>=D2,\"Yes\",\"No\")",
  "A3": "=promos!A3",
  "B3": "=promos!C3-promos!B3",
  "C3": "=promos!C3*(promos!E3-promos!F3)-promos!B3*(promos!D3-promos!F3)-promos!G3",
  "D3": "=ROUNDUP((promos!B3*(promos!D3-promos!F3)+promos!G3)/(promos!E3-promos!F3),0)",
  "E3": "=IF(promos!C3>=D3,\"Yes\",\"No\")",
  "A4": "=promos!A4",
  "B4": "=promos!C4-promos!B4",
  "C4": "=promos!C4*(promos!E4-promos!F4)-promos!B4*(promos!D4-promos!F4)-promos!G4",
  "D4": "=ROUNDUP((promos!B4*(promos!D4-promos!F4)+promos!G4)/(promos!E4-promos!F4),0)",
  "E4": "=IF(promos!C4>=D4,\"Yes\",\"No\")",
  "A5": "=promos!A5",
  "B5": "=promos!C5-promos!B5",
  "C5": "=promos!C5*(promos!E5-promos!F5)-promos!B5*(promos!D5-promos!F5)-promos!G5",
  "D5": "=ROUNDUP((promos!B5*(promos!D5-promos!F5)+promos!G5)/(promos!E5-promos!F5),0)",
  "E5": "=IF(promos!C5>=D5,\"Yes\",\"No\")",
  "A6": "=promos!A6",
  "B6": "=promos!C6-promos!B6",
  "C6": "=promos!C6*(promos!E6-promos!F6)-promos!B6*(promos!D6-promos!F6)-promos!G6",
  "D6": "=ROUNDUP((promos!B6*(promos!D6-promos!F6)+promos!G6)/(promos!E6-promos!F6),0)",
  "E6": "=IF(promos!C6>=D6,\"Yes\",\"No\")",
  "A7": "=promos!A7",
  "B7": "=promos!C7-promos!B7",
  "C7": "=promos!C7*(promos!E7-promos!F7)-promos!B7*(promos!D7-promos!F7)-promos!G7",
  "D7": "=ROUNDUP((promos!B7*(promos!D7-promos!F7)+promos!G7)/(promos!E7-promos!F7),0)",
  "E7": "=IF(promos!C7>=D7,\"Yes\",\"No\")"
}
```

## Lỗi thường gặp

- Tính toàn bộ số lượng khuyến mãi là bán thêm -> nhiều sản phẩm đằng nào cũng bán được
- Chỉ tính lãi của số bán thêm -> quên phần giảm giá cho khách vốn sẵn sàng trả giá thường
- ROUND có thể làm tròn xuống -> thiếu một sản phẩm và chương trình vẫn lỗ

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
