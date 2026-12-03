## Cách làm

1. Trong Excel ngày là số, nên một tháng là một khoảng số: từ ngày 1 tới ngày cuối tháng.
2. `EOMONTH(ngày, 0)` trả về ngày cuối của tháng chứa ngày đó (tự lo 28, 30 hay 31 ngày).
3. `=SUMIFS(sales!$H$2:$H$31,sales!$B$2:$B$31,">="&$A2,sales!$B$2:$B$31,"<="&EOMONTH($A2,0),sales!$J$2:$J$31,"No")`, rồi dùng cùng các cặp trong COUNTIFS; kéo xuống dòng 4.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "B2": "=SUMIFS(sales!$H$2:$H$31,sales!$B$2:$B$31,\">=\"&$A2,sales!$B$2:$B$31,\"<=\"&EOMONTH($A2,0),sales!$J$2:$J$31,\"No\")",
  "C2": "=COUNTIFS(sales!$B$2:$B$31,\">=\"&$A2,sales!$B$2:$B$31,\"<=\"&EOMONTH($A2,0),sales!$J$2:$J$31,\"No\")",
  "B3": "=SUMIFS(sales!$H$2:$H$31,sales!$B$2:$B$31,\">=\"&$A3,sales!$B$2:$B$31,\"<=\"&EOMONTH($A3,0),sales!$J$2:$J$31,\"No\")",
  "C3": "=COUNTIFS(sales!$B$2:$B$31,\">=\"&$A3,sales!$B$2:$B$31,\"<=\"&EOMONTH($A3,0),sales!$J$2:$J$31,\"No\")",
  "B4": "=SUMIFS(sales!$H$2:$H$31,sales!$B$2:$B$31,\">=\"&$A4,sales!$B$2:$B$31,\"<=\"&EOMONTH($A4,0),sales!$J$2:$J$31,\"No\")",
  "C4": "=COUNTIFS(sales!$B$2:$B$31,\">=\"&$A4,sales!$B$2:$B$31,\"<=\"&EOMONTH($A4,0),sales!$J$2:$J$31,\"No\")"
}
```

## Lỗi thường gặp

- Dùng ">"&$A2 -> giao dịch ngày mùng 1 bị bỏ sót
- Dùng "<"&EOMONTH(...) -> giao dịch ngày cuối tháng bị bỏ sót
- Giữ cả giao dịch bị trả -> hàng bị trả lại không phải doanh thu

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
