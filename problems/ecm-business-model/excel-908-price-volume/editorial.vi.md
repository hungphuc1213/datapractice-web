## Cách làm

1. Luôn kiểm tra C + D = B.
2. `ABS` dùng để so độ lớn.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=sales!A2",
  "B2": "=sales!D2*sales!E2-sales!B2*sales!C2",
  "C2": "=(sales!E2-sales!C2)*sales!B2",
  "D2": "=(sales!D2-sales!B2)*sales!E2",
  "E2": "=IF(ABS(D2)>ABS(C2),\"Price\",\"Volume\")",
  "A3": "=sales!A3",
  "B3": "=sales!D3*sales!E3-sales!B3*sales!C3",
  "C3": "=(sales!E3-sales!C3)*sales!B3",
  "D3": "=(sales!D3-sales!B3)*sales!E3",
  "E3": "=IF(ABS(D3)>ABS(C3),\"Price\",\"Volume\")",
  "A4": "=sales!A4",
  "B4": "=sales!D4*sales!E4-sales!B4*sales!C4",
  "C4": "=(sales!E4-sales!C4)*sales!B4",
  "D4": "=(sales!D4-sales!B4)*sales!E4",
  "E4": "=IF(ABS(D4)>ABS(C4),\"Price\",\"Volume\")",
  "A5": "=sales!A5",
  "B5": "=sales!D5*sales!E5-sales!B5*sales!C5",
  "C5": "=(sales!E5-sales!C5)*sales!B5",
  "D5": "=(sales!D5-sales!B5)*sales!E5",
  "E5": "=IF(ABS(D5)>ABS(C5),\"Price\",\"Volume\")",
  "A6": "=sales!A6",
  "B6": "=sales!D6*sales!E6-sales!B6*sales!C6",
  "C6": "=(sales!E6-sales!C6)*sales!B6",
  "D6": "=(sales!D6-sales!B6)*sales!E6",
  "E6": "=IF(ABS(D6)>ABS(C6),\"Price\",\"Volume\")",
  "A7": "=sales!A7",
  "B7": "=sales!D7*sales!E7-sales!B7*sales!C7",
  "C7": "=(sales!E7-sales!C7)*sales!B7",
  "D7": "=(sales!D7-sales!B7)*sales!E7",
  "E7": "=IF(ABS(D7)>ABS(C7),\"Price\",\"Volume\")"
}
```

## Lỗi thường gặp

- Nhân số lượng với giá mới -> một phần thay đổi giá bị tính hai lần
- Áp thay đổi giá lên số lượng cũ -> hai phần không còn cộng lại đủ
- So sánh số có dấu -> đợt giảm giá mạnh trông nhỏ hơn một mức tăng rất ít

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
