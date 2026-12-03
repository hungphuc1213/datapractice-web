## Cách làm

1. Bảng chéo cần hai nhãn di chuyển: vùng (bên trái, cột A) và dòng sản phẩm (phía trên, dòng 1).
2. `$A2` cố định cột, `B$1` cố định dòng: `=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$E$2:$E$31,B$1,sales!$J$2:$J$31,"No")`.
3. Kéo B2 sang phải tới D2, rồi kéo B2:D2 xuống dòng 5. Bấm vào C4 để kiểm tra: phải thấy `$A4` và `C$1`.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "B2": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$E$2:$E$31,B$1,sales!$J$2:$J$31,\"No\")",
  "C2": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$E$2:$E$31,C$1,sales!$J$2:$J$31,\"No\")",
  "D2": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$E$2:$E$31,D$1,sales!$J$2:$J$31,\"No\")",
  "B3": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A3,sales!$E$2:$E$31,B$1,sales!$J$2:$J$31,\"No\")",
  "C3": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A3,sales!$E$2:$E$31,C$1,sales!$J$2:$J$31,\"No\")",
  "D3": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A3,sales!$E$2:$E$31,D$1,sales!$J$2:$J$31,\"No\")",
  "B4": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A4,sales!$E$2:$E$31,B$1,sales!$J$2:$J$31,\"No\")",
  "C4": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A4,sales!$E$2:$E$31,C$1,sales!$J$2:$J$31,\"No\")",
  "D4": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A4,sales!$E$2:$E$31,D$1,sales!$J$2:$J$31,\"No\")",
  "B5": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A5,sales!$E$2:$E$31,B$1,sales!$J$2:$J$31,\"No\")",
  "C5": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A5,sales!$E$2:$E$31,C$1,sales!$J$2:$J$31,\"No\")",
  "D5": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A5,sales!$E$2:$E$31,D$1,sales!$J$2:$J$31,\"No\")"
}
```

## Lỗi thường gặp

- Viết A2 thay vì $A2 -> khi kéo sang phải điều kiện vùng thành B2, C2 (là số)
- Viết B1 thay vì B$1 -> khi kéo xuống điều kiện dòng sản phẩm thành B2, B3 (là số)
- Giữ cả giao dịch bị trả -> hàng bị trả lại không phải doanh thu

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
