## Cách làm

1. `MAXIFS` và `MINIFS` dùng giống `SUMIFS`: `=MAXIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A2,sales!$J$2:$J$31,"No")`.
2. Điều kiện số trên chính cột doanh thu: `sales!$H$2:$H$31,">="&settings!$C$2` bên trong `COUNTIFS`.
3. Kéo B2:D2 xuống dòng 4.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "B2": "=MAXIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A2,sales!$J$2:$J$31,\"No\")",
  "C2": "=MINIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A2,sales!$J$2:$J$31,\"No\")",
  "D2": "=COUNTIFS(sales!$E$2:$E$31,$A2,sales!$H$2:$H$31,\">=\"&settings!$C$2,sales!$J$2:$J$31,\"No\")",
  "B3": "=MAXIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A3,sales!$J$2:$J$31,\"No\")",
  "C3": "=MINIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A3,sales!$J$2:$J$31,\"No\")",
  "D3": "=COUNTIFS(sales!$E$2:$E$31,$A3,sales!$H$2:$H$31,\">=\"&settings!$C$2,sales!$J$2:$J$31,\"No\")",
  "B4": "=MAXIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A4,sales!$J$2:$J$31,\"No\")",
  "C4": "=MINIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A4,sales!$J$2:$J$31,\"No\")",
  "D4": "=COUNTIFS(sales!$E$2:$E$31,$A4,sales!$H$2:$H$31,\">=\"&settings!$C$2,sales!$J$2:$J$31,\"No\")"
}
```

## Lỗi thường gặp

- Dùng MAX cho cả sheet -> giá trị lớn nhất phải theo từng dòng sản phẩm (MAXIFS)
- Không loại hàng trả trong MINIFS -> một giao dịch nhỏ bị trả trở thành giá trị nhỏ nhất
- Dùng ">"&big_sale_min -> giao dịch đúng bằng ngưỡng cũng là giao dịch lớn

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
