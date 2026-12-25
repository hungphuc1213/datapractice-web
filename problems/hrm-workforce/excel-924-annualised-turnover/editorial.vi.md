## Cách làm

1. Tính headcount cuối kỳ trước rồi dùng lại.
2. `$A$2` giữ nguyên ô cài đặt khi kéo xuống.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=departments!A2",
  "B2": "=departments!B2+departments!C2-departments!D2-departments!E2",
  "C2": "=ROUND((departments!D2+departments!E2)/((departments!B2+B2)/2)*12/settings!$A$2,4)",
  "D2": "=ROUND(departments!D2/((departments!B2+B2)/2)*12/settings!$A$2,4)",
  "E2": "=IF(D2>settings!$B$2,\"Alarm\",\"OK\")",
  "A3": "=departments!A3",
  "B3": "=departments!B3+departments!C3-departments!D3-departments!E3",
  "C3": "=ROUND((departments!D3+departments!E3)/((departments!B3+B3)/2)*12/settings!$A$2,4)",
  "D3": "=ROUND(departments!D3/((departments!B3+B3)/2)*12/settings!$A$2,4)",
  "E3": "=IF(D3>settings!$B$2,\"Alarm\",\"OK\")",
  "A4": "=departments!A4",
  "B4": "=departments!B4+departments!C4-departments!D4-departments!E4",
  "C4": "=ROUND((departments!D4+departments!E4)/((departments!B4+B4)/2)*12/settings!$A$2,4)",
  "D4": "=ROUND(departments!D4/((departments!B4+B4)/2)*12/settings!$A$2,4)",
  "E4": "=IF(D4>settings!$B$2,\"Alarm\",\"OK\")",
  "A5": "=departments!A5",
  "B5": "=departments!B5+departments!C5-departments!D5-departments!E5",
  "C5": "=ROUND((departments!D5+departments!E5)/((departments!B5+B5)/2)*12/settings!$A$2,4)",
  "D5": "=ROUND(departments!D5/((departments!B5+B5)/2)*12/settings!$A$2,4)",
  "E5": "=IF(D5>settings!$B$2,\"Alarm\",\"OK\")",
  "A6": "=departments!A6",
  "B6": "=departments!B6+departments!C6-departments!D6-departments!E6",
  "C6": "=ROUND((departments!D6+departments!E6)/((departments!B6+B6)/2)*12/settings!$A$2,4)",
  "D6": "=ROUND(departments!D6/((departments!B6+B6)/2)*12/settings!$A$2,4)",
  "E6": "=IF(D6>settings!$B$2,\"Alarm\",\"OK\")",
  "A7": "=departments!A7",
  "B7": "=departments!B7+departments!C7-departments!D7-departments!E7",
  "C7": "=ROUND((departments!D7+departments!E7)/((departments!B7+B7)/2)*12/settings!$A$2,4)",
  "D7": "=ROUND(departments!D7/((departments!B7+B7)/2)*12/settings!$A$2,4)",
  "E7": "=IF(D7>settings!$B$2,\"Alarm\",\"OK\")"
}
```

## Lỗi thường gặp

- Chia cho headcount đầu kỳ -> sai khi phòng ban tăng hoặc giảm người
- Quên quy năm -> tỷ lệ của một quý trông vô hại
- Xét turnover tổng -> quyết định của công ty cũng gây báo động

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
