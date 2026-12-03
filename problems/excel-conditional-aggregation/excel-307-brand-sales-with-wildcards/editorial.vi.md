## Cách làm

1. Trong điều kiện của SUMIFS/COUNTIFS, `*` nghĩa là "ký tự bất kỳ" và `?` là "một ký tự": `"NOVA-*"` khớp NOVA-1042.
2. Nối ký tự đại diện vào ô: `=SUMIFS(sales!$H$2:$H$31,sales!$F$2:$F$31,settings!$D$2&"*",sales!$J$2:$J$31,"No")`.
3. Dùng cùng điều kiện trong `COUNTIFS` để đếm số giao dịch.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=SUMIFS(sales!$H$2:$H$31,sales!$F$2:$F$31,settings!$D$2&\"*\",sales!$J$2:$J$31,\"No\")",
  "B2": "=COUNTIFS(sales!$F$2:$F$31,settings!$D$2&\"*\",sales!$J$2:$J$31,\"No\")"
}
```

## Lỗi thường gặp

- So khớp SKU với tiền tố một cách chính xác -> không SKU nào bằng đúng NOVA-, cần thêm ký tự đại diện *
- Gõ tay "NOVA-*" -> thương hiệu cần phân tích nằm ở settings!D2 và thay đổi giữa các test
- Giữ cả giao dịch bị trả -> hàng bị trả lại không phải doanh thu

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
