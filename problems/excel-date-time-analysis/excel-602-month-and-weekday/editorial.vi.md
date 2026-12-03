## Cách làm

1. `YEAR`, `MONTH`, `DAY` tách một ngày; `DATE(năm, tháng, ngày)` tạo ngày: `=DATE(YEAR(bookings!C2),MONTH(bookings!C2),1)`.
2. `WEEKDAY(ngày, 2)` đánh số Thứ Hai là 1 tới Chủ nhật là 7, nên cuối tuần là >= 6.
3. Dùng lại C2: `=IF(C2>=6,"Weekend","Weekday")`. Kéo B2:D2 xuống.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=bookings!A2",
  "B2": "=DATE(YEAR(bookings!C2),MONTH(bookings!C2),1)",
  "C2": "=WEEKDAY(bookings!C2,2)",
  "D2": "=IF(C2>=6,\"Weekend\",\"Weekday\")",
  "A3": "=bookings!A3",
  "B3": "=DATE(YEAR(bookings!C3),MONTH(bookings!C3),1)",
  "C3": "=WEEKDAY(bookings!C3,2)",
  "D3": "=IF(C3>=6,\"Weekend\",\"Weekday\")",
  "A4": "=bookings!A4",
  "B4": "=DATE(YEAR(bookings!C4),MONTH(bookings!C4),1)",
  "C4": "=WEEKDAY(bookings!C4,2)",
  "D4": "=IF(C4>=6,\"Weekend\",\"Weekday\")",
  "A5": "=bookings!A5",
  "B5": "=DATE(YEAR(bookings!C5),MONTH(bookings!C5),1)",
  "C5": "=WEEKDAY(bookings!C5,2)",
  "D5": "=IF(C5>=6,\"Weekend\",\"Weekday\")",
  "A6": "=bookings!A6",
  "B6": "=DATE(YEAR(bookings!C6),MONTH(bookings!C6),1)",
  "C6": "=WEEKDAY(bookings!C6,2)",
  "D6": "=IF(C6>=6,\"Weekend\",\"Weekday\")",
  "A7": "=bookings!A7",
  "B7": "=DATE(YEAR(bookings!C7),MONTH(bookings!C7),1)",
  "C7": "=WEEKDAY(bookings!C7,2)",
  "D7": "=IF(C7>=6,\"Weekend\",\"Weekday\")",
  "A8": "=bookings!A8",
  "B8": "=DATE(YEAR(bookings!C8),MONTH(bookings!C8),1)",
  "C8": "=WEEKDAY(bookings!C8,2)",
  "D8": "=IF(C8>=6,\"Weekend\",\"Weekday\")",
  "A9": "=bookings!A9",
  "B9": "=DATE(YEAR(bookings!C9),MONTH(bookings!C9),1)",
  "C9": "=WEEKDAY(bookings!C9,2)",
  "D9": "=IF(C9>=6,\"Weekend\",\"Weekday\")",
  "A10": "=bookings!A10",
  "B10": "=DATE(YEAR(bookings!C10),MONTH(bookings!C10),1)",
  "C10": "=WEEKDAY(bookings!C10,2)",
  "D10": "=IF(C10>=6,\"Weekend\",\"Weekday\")",
  "A11": "=bookings!A11",
  "B11": "=DATE(YEAR(bookings!C11),MONTH(bookings!C11),1)",
  "C11": "=WEEKDAY(bookings!C11,2)",
  "D11": "=IF(C11>=6,\"Weekend\",\"Weekday\")",
  "A12": "=bookings!A12",
  "B12": "=DATE(YEAR(bookings!C12),MONTH(bookings!C12),1)",
  "C12": "=WEEKDAY(bookings!C12,2)",
  "D12": "=IF(C12>=6,\"Weekend\",\"Weekday\")",
  "A13": "=bookings!A13",
  "B13": "=DATE(YEAR(bookings!C13),MONTH(bookings!C13),1)",
  "C13": "=WEEKDAY(bookings!C13,2)",
  "D13": "=IF(C13>=6,\"Weekend\",\"Weekday\")",
  "A14": "=bookings!A14",
  "B14": "=DATE(YEAR(bookings!C14),MONTH(bookings!C14),1)",
  "C14": "=WEEKDAY(bookings!C14,2)",
  "D14": "=IF(C14>=6,\"Weekend\",\"Weekday\")",
  "A15": "=bookings!A15",
  "B15": "=DATE(YEAR(bookings!C15),MONTH(bookings!C15),1)",
  "C15": "=WEEKDAY(bookings!C15,2)",
  "D15": "=IF(C15>=6,\"Weekend\",\"Weekday\")",
  "A16": "=bookings!A16",
  "B16": "=DATE(YEAR(bookings!C16),MONTH(bookings!C16),1)",
  "C16": "=WEEKDAY(bookings!C16,2)",
  "D16": "=IF(C16>=6,\"Weekend\",\"Weekday\")"
}
```

## Lỗi thường gặp

- Dùng EOMONTH(ngày,-1) -> đó là ngày cuối tháng trước; ngày đầu tháng là kết quả đó + 1
- Dùng WEEKDAY không có kiểu 2 -> Chủ nhật = 1 và Thứ Hai = 2
- Dùng >= 5 -> Thứ Sáu (5) là ngày thường

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
