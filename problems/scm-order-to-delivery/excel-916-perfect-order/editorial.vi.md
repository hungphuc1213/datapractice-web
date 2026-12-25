## Cách làm

1. Nhân bốn tỷ số với nhau.
2. `MATCH(MIN(…), …, 0)` cho vị trí, `INDEX` trên dòng 1 cho tên.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=hubs!A2",
  "B2": "=ROUND(hubs!C2/hubs!B2*hubs!D2/hubs!B2*hubs!E2/hubs!B2*hubs!F2/hubs!B2,4)",
  "C2": "=ROUND(hubs!B2*B2,0)",
  "D2": "=INDEX(hubs!$C$1:$F$1,MATCH(MIN(hubs!C2:F2),hubs!C2:F2,0))",
  "A3": "=hubs!A3",
  "B3": "=ROUND(hubs!C3/hubs!B3*hubs!D3/hubs!B3*hubs!E3/hubs!B3*hubs!F3/hubs!B3,4)",
  "C3": "=ROUND(hubs!B3*B3,0)",
  "D3": "=INDEX(hubs!$C$1:$F$1,MATCH(MIN(hubs!C3:F3),hubs!C3:F3,0))",
  "A4": "=hubs!A4",
  "B4": "=ROUND(hubs!C4/hubs!B4*hubs!D4/hubs!B4*hubs!E4/hubs!B4*hubs!F4/hubs!B4,4)",
  "C4": "=ROUND(hubs!B4*B4,0)",
  "D4": "=INDEX(hubs!$C$1:$F$1,MATCH(MIN(hubs!C4:F4),hubs!C4:F4,0))",
  "A5": "=hubs!A5",
  "B5": "=ROUND(hubs!C5/hubs!B5*hubs!D5/hubs!B5*hubs!E5/hubs!B5*hubs!F5/hubs!B5,4)",
  "C5": "=ROUND(hubs!B5*B5,0)",
  "D5": "=INDEX(hubs!$C$1:$F$1,MATCH(MIN(hubs!C5:F5),hubs!C5:F5,0))",
  "A6": "=hubs!A6",
  "B6": "=ROUND(hubs!C6/hubs!B6*hubs!D6/hubs!B6*hubs!E6/hubs!B6*hubs!F6/hubs!B6,4)",
  "C6": "=ROUND(hubs!B6*B6,0)",
  "D6": "=INDEX(hubs!$C$1:$F$1,MATCH(MIN(hubs!C6:F6),hubs!C6:F6,0))",
  "A7": "=hubs!A7",
  "B7": "=ROUND(hubs!C7/hubs!B7*hubs!D7/hubs!B7*hubs!E7/hubs!B7*hubs!F7/hubs!B7,4)",
  "C7": "=ROUND(hubs!B7*B7,0)",
  "D7": "=INDEX(hubs!$C$1:$F$1,MATCH(MIN(hubs!C7:F7),hubs!C7:F7,0))"
}
```

## Lỗi thường gặp

- Lấy trung bình bốn tỷ lệ -> bốn khâu 95% trông như 95%, nhưng chỉ 81% đơn là hoàn hảo
- Lấy khâu nhỏ nhất làm số đơn hoàn hảo -> các khâu khác còn lỗi ở những đơn khác
- Tìm khâu tốt nhất thay vì yếu nhất

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
