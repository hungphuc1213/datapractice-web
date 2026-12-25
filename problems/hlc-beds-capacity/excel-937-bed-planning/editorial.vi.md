## Cách làm

1. Số ca nhập viện × số ngày nằm viện cho tổng số ngày giường.
2. Chia cho số ngày để ra số bệnh nhân mỗi đêm, rồi chia cho công suất mục tiêu.
3. Cố định cả hai ô cài đặt bằng `$`.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=wards!A2",
  "B2": "=ROUND(wards!B2*wards!C2/(wards!D2*settings!$A$2),4)",
  "C2": "=ROUNDUP(ROUND(wards!B2*wards!C2/settings!$A$2/settings!$B$2,6),0)",
  "D2": "=wards!D2-C2",
  "E2": "=ROUNDUP(ROUND(wards!B2*wards!E2/settings!$A$2/settings!$B$2,6),0)",
  "F2": "=IF(D2>=0,\"Enough beds\",IF(wards!D2>=E2,\"Shorten the stay\",\"Add beds\"))",
  "A3": "=wards!A3",
  "B3": "=ROUND(wards!B3*wards!C3/(wards!D3*settings!$A$2),4)",
  "C3": "=ROUNDUP(ROUND(wards!B3*wards!C3/settings!$A$2/settings!$B$2,6),0)",
  "D3": "=wards!D3-C3",
  "E3": "=ROUNDUP(ROUND(wards!B3*wards!E3/settings!$A$2/settings!$B$2,6),0)",
  "F3": "=IF(D3>=0,\"Enough beds\",IF(wards!D3>=E3,\"Shorten the stay\",\"Add beds\"))",
  "A4": "=wards!A4",
  "B4": "=ROUND(wards!B4*wards!C4/(wards!D4*settings!$A$2),4)",
  "C4": "=ROUNDUP(ROUND(wards!B4*wards!C4/settings!$A$2/settings!$B$2,6),0)",
  "D4": "=wards!D4-C4",
  "E4": "=ROUNDUP(ROUND(wards!B4*wards!E4/settings!$A$2/settings!$B$2,6),0)",
  "F4": "=IF(D4>=0,\"Enough beds\",IF(wards!D4>=E4,\"Shorten the stay\",\"Add beds\"))",
  "A5": "=wards!A5",
  "B5": "=ROUND(wards!B5*wards!C5/(wards!D5*settings!$A$2),4)",
  "C5": "=ROUNDUP(ROUND(wards!B5*wards!C5/settings!$A$2/settings!$B$2,6),0)",
  "D5": "=wards!D5-C5",
  "E5": "=ROUNDUP(ROUND(wards!B5*wards!E5/settings!$A$2/settings!$B$2,6),0)",
  "F5": "=IF(D5>=0,\"Enough beds\",IF(wards!D5>=E5,\"Shorten the stay\",\"Add beds\"))",
  "A6": "=wards!A6",
  "B6": "=ROUND(wards!B6*wards!C6/(wards!D6*settings!$A$2),4)",
  "C6": "=ROUNDUP(ROUND(wards!B6*wards!C6/settings!$A$2/settings!$B$2,6),0)",
  "D6": "=wards!D6-C6",
  "E6": "=ROUNDUP(ROUND(wards!B6*wards!E6/settings!$A$2/settings!$B$2,6),0)",
  "F6": "=IF(D6>=0,\"Enough beds\",IF(wards!D6>=E6,\"Shorten the stay\",\"Add beds\"))",
  "A7": "=wards!A7",
  "B7": "=ROUND(wards!B7*wards!C7/(wards!D7*settings!$A$2),4)",
  "C7": "=ROUNDUP(ROUND(wards!B7*wards!C7/settings!$A$2/settings!$B$2,6),0)",
  "D7": "=wards!D7-C7",
  "E7": "=ROUNDUP(ROUND(wards!B7*wards!E7/settings!$A$2/settings!$B$2,6),0)",
  "F7": "=IF(D7>=0,\"Enough beds\",IF(wards!D7>=E7,\"Shorten the stay\",\"Add beds\"))"
}
```

## Lỗi thường gặp

- Lập kế hoạch với mọi giường đều kín mỗi đêm
- Làm tròn thông thường: có khoa thiếu một giường
- Thêm giường ở mọi nơi mà không xét phương án rút ngắn ngày nằm viện

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
