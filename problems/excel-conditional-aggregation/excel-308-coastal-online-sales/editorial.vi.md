## Cách làm

1. Mọi điều kiện trong một `SUMIFS` phải cùng TRUE, nên hai giá trị khác nhau của cùng một cột không bao giờ khớp cùng lúc.
2. HOẶC = mỗi giá trị một SUMIFS rồi cộng lại: `=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,"North",sales!$D$2:$D$31,"Online",sales!$J$2:$J$31,"No")+SUMIFS(…"East"…)`.
3. Làm tương tự với `COUNTIFS` để đếm số giao dịch.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,\"North\",sales!$D$2:$D$31,\"Online\",sales!$J$2:$J$31,\"No\")+SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,\"East\",sales!$D$2:$D$31,\"Online\",sales!$J$2:$J$31,\"No\")",
  "B2": "=COUNTIFS(sales!$C$2:$C$31,\"North\",sales!$D$2:$D$31,\"Online\",sales!$J$2:$J$31,\"No\")+COUNTIFS(sales!$C$2:$C$31,\"East\",sales!$D$2:$D$31,\"Online\",sales!$J$2:$J$31,\"No\")"
}
```

## Lỗi thường gặp

- Đặt "North" và "East" thành hai điều kiện trên cùng cột vùng -> một giao dịch không thể thuộc cả hai vùng, kết quả bằng 0
- Quên điều kiện kênh -> doanh số cửa hàng của các vùng ven biển bị cộng vào
- Giữ cả giao dịch bị trả -> hàng bị trả lại không phải doanh thu

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
