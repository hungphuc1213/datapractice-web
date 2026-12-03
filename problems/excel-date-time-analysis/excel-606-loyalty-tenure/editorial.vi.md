## Cách làm

1. `DATEDIF(bắt_đầu, kết_thúc, "Y")` trả về số năm tròn ("M" tháng, "D" ngày). Ngày kỷ niệm được tính.
2. `=DATEDIF(bookings!H2,settings!$A$2,"Y")`.
3. Xếp hạng bằng IF lồng nhau từ cao xuống: `=IF(B2>=5,"Platinum",IF(B2>=2,"Gold","Member"))`. Kéo xuống.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=bookings!A2",
  "B2": "=DATEDIF(bookings!H2,settings!$A$2,\"Y\")",
  "C2": "=IF(B2>=5,\"Platinum\",IF(B2>=2,\"Gold\",\"Member\"))",
  "A3": "=bookings!A3",
  "B3": "=DATEDIF(bookings!H3,settings!$A$2,\"Y\")",
  "C3": "=IF(B3>=5,\"Platinum\",IF(B3>=2,\"Gold\",\"Member\"))",
  "A4": "=bookings!A4",
  "B4": "=DATEDIF(bookings!H4,settings!$A$2,\"Y\")",
  "C4": "=IF(B4>=5,\"Platinum\",IF(B4>=2,\"Gold\",\"Member\"))",
  "A5": "=bookings!A5",
  "B5": "=DATEDIF(bookings!H5,settings!$A$2,\"Y\")",
  "C5": "=IF(B5>=5,\"Platinum\",IF(B5>=2,\"Gold\",\"Member\"))",
  "A6": "=bookings!A6",
  "B6": "=DATEDIF(bookings!H6,settings!$A$2,\"Y\")",
  "C6": "=IF(B6>=5,\"Platinum\",IF(B6>=2,\"Gold\",\"Member\"))",
  "A7": "=bookings!A7",
  "B7": "=DATEDIF(bookings!H7,settings!$A$2,\"Y\")",
  "C7": "=IF(B7>=5,\"Platinum\",IF(B7>=2,\"Gold\",\"Member\"))",
  "A8": "=bookings!A8",
  "B8": "=DATEDIF(bookings!H8,settings!$A$2,\"Y\")",
  "C8": "=IF(B8>=5,\"Platinum\",IF(B8>=2,\"Gold\",\"Member\"))",
  "A9": "=bookings!A9",
  "B9": "=DATEDIF(bookings!H9,settings!$A$2,\"Y\")",
  "C9": "=IF(B9>=5,\"Platinum\",IF(B9>=2,\"Gold\",\"Member\"))",
  "A10": "=bookings!A10",
  "B10": "=DATEDIF(bookings!H10,settings!$A$2,\"Y\")",
  "C10": "=IF(B10>=5,\"Platinum\",IF(B10>=2,\"Gold\",\"Member\"))",
  "A11": "=bookings!A11",
  "B11": "=DATEDIF(bookings!H11,settings!$A$2,\"Y\")",
  "C11": "=IF(B11>=5,\"Platinum\",IF(B11>=2,\"Gold\",\"Member\"))",
  "A12": "=bookings!A12",
  "B12": "=DATEDIF(bookings!H12,settings!$A$2,\"Y\")",
  "C12": "=IF(B12>=5,\"Platinum\",IF(B12>=2,\"Gold\",\"Member\"))",
  "A13": "=bookings!A13",
  "B13": "=DATEDIF(bookings!H13,settings!$A$2,\"Y\")",
  "C13": "=IF(B13>=5,\"Platinum\",IF(B13>=2,\"Gold\",\"Member\"))",
  "A14": "=bookings!A14",
  "B14": "=DATEDIF(bookings!H14,settings!$A$2,\"Y\")",
  "C14": "=IF(B14>=5,\"Platinum\",IF(B14>=2,\"Gold\",\"Member\"))",
  "A15": "=bookings!A15",
  "B15": "=DATEDIF(bookings!H15,settings!$A$2,\"Y\")",
  "C15": "=IF(B15>=5,\"Platinum\",IF(B15>=2,\"Gold\",\"Member\"))",
  "A16": "=bookings!A16",
  "B16": "=DATEDIF(bookings!H16,settings!$A$2,\"Y\")",
  "C16": "=IF(B16>=5,\"Platinum\",IF(B16>=2,\"Gold\",\"Member\"))"
}
```

## Lỗi thường gặp

- Lấy năm trừ năm (YEAR − YEAR) -> thành viên vào tháng 10/2024 chưa tròn 2 năm vào tháng 7/2026
- Dùng > thay cho >= -> tròn đúng 2 hoặc 5 năm là đạt hạng
- Viết settings!A2 không có $ -> dưới dòng 2 ngày kết thúc là ô trống và DATEDIF bị lỗi

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
