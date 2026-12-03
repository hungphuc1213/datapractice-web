## Cách làm

1. Điều kiện có toán tử là chuỗi chữ: `">="&settings!$A$2` tạo ra `">=46030"` từ ngày trong ô.
2. Dùng cột ngày hai lần, mỗi lần cho một đầu mút: `=SUMIFS(sales!$H$2:$H$31,sales!$B$2:$B$31,">="&settings!$A$2,sales!$B$2:$B$31,"<="&settings!$B$2,sales!$J$2:$J$31,"No")`.
3. `COUNTIFS` nhận đúng các cặp đó, không có vùng tổng.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=SUMIFS(sales!$H$2:$H$31,sales!$B$2:$B$31,\">=\"&settings!$A$2,sales!$B$2:$B$31,\"<=\"&settings!$B$2,sales!$J$2:$J$31,\"No\")",
  "B2": "=COUNTIFS(sales!$B$2:$B$31,\">=\"&settings!$A$2,sales!$B$2:$B$31,\"<=\"&settings!$B$2,sales!$J$2:$J$31,\"No\")"
}
```

## Lỗi thường gặp

- Dùng "<"&end_date -> giao dịch vào ngày cuối của khoảng bị bỏ sót
- Dùng ">"&start_date -> giao dịch vào ngày đầu của khoảng bị bỏ sót
- Giữ cả giao dịch bị trả -> hàng bị trả lại không phải doanh thu

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
