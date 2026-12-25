## Cách làm

1. Chi phí lưu một đơn vị trong một năm = tỷ lệ × giá vốn.
2. Thùng: `ROUNDUP(eoq/carton,0)*carton`.
3. Số lần đặt mỗi năm = nhu cầu ÷ lượng đặt (không cần là số nguyên).

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=items!A2",
  "B2": "=ROUND(SQRT(2*items!B2*items!C2/(settings!$A$2*items!D2)),1)",
  "C2": "=ROUNDUP(B2/items!E2,0)*items!E2",
  "D2": "=ROUND(items!B2/C2*items!C2+C2/2*settings!$A$2*items!D2,0)",
  "A3": "=items!A3",
  "B3": "=ROUND(SQRT(2*items!B3*items!C3/(settings!$A$2*items!D3)),1)",
  "C3": "=ROUNDUP(B3/items!E3,0)*items!E3",
  "D3": "=ROUND(items!B3/C3*items!C3+C3/2*settings!$A$2*items!D3,0)",
  "A4": "=items!A4",
  "B4": "=ROUND(SQRT(2*items!B4*items!C4/(settings!$A$2*items!D4)),1)",
  "C4": "=ROUNDUP(B4/items!E4,0)*items!E4",
  "D4": "=ROUND(items!B4/C4*items!C4+C4/2*settings!$A$2*items!D4,0)",
  "A5": "=items!A5",
  "B5": "=ROUND(SQRT(2*items!B5*items!C5/(settings!$A$2*items!D5)),1)",
  "C5": "=ROUNDUP(B5/items!E5,0)*items!E5",
  "D5": "=ROUND(items!B5/C5*items!C5+C5/2*settings!$A$2*items!D5,0)",
  "A6": "=items!A6",
  "B6": "=ROUND(SQRT(2*items!B6*items!C6/(settings!$A$2*items!D6)),1)",
  "C6": "=ROUNDUP(B6/items!E6,0)*items!E6",
  "D6": "=ROUND(items!B6/C6*items!C6+C6/2*settings!$A$2*items!D6,0)",
  "A7": "=items!A7",
  "B7": "=ROUND(SQRT(2*items!B7*items!C7/(settings!$A$2*items!D7)),1)",
  "C7": "=ROUNDUP(B7/items!E7,0)*items!E7",
  "D7": "=ROUND(items!B7/C7*items!C7+C7/2*settings!$A$2*items!D7,0)",
  "A8": "=items!A8",
  "B8": "=ROUND(SQRT(2*items!B8*items!C8/(settings!$A$2*items!D8)),1)",
  "C8": "=ROUNDUP(B8/items!E8,0)*items!E8",
  "D8": "=ROUND(items!B8/C8*items!C8+C8/2*settings!$A$2*items!D8,0)"
}
```

## Lỗi thường gặp

- Dùng 0.2 làm chi phí lưu một đơn vị -> sản phẩm đắt phải tốn nhiều chi phí lưu hơn sản phẩm rẻ
- Đặt đúng số EOQ -> nhà cung cấp không bán lẻ thùng
- Tính lưu trọn lô cả năm -> tồn giảm từ Q về 0 nên trung bình chỉ là Q ÷ 2

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
