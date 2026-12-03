## Cách làm

1. Tháng 1-3 -> 1, 4-6 -> 2…: `ROUNDUP(tháng/3, 0)` làm tròn lên 1/3, 2/3, 3/3 thành 1.
2. `EDATE(ngày, n)` dịch một ngày đi n tháng. Dịch +9 tháng đẩy tháng 4-12 sang năm sau: `YEAR(EDATE(d,9))`.
3. Dịch −3 tháng biến tháng 4 thành tháng 1, nên công thức quý theo lịch cho ra quý tài chính 1.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=bookings!A2",
  "B2": "=ROUNDUP(MONTH(bookings!C2)/3,0)",
  "C2": "=YEAR(EDATE(bookings!C2,9))",
  "D2": "=ROUNDUP(MONTH(EDATE(bookings!C2,-3))/3,0)",
  "A3": "=bookings!A3",
  "B3": "=ROUNDUP(MONTH(bookings!C3)/3,0)",
  "C3": "=YEAR(EDATE(bookings!C3,9))",
  "D3": "=ROUNDUP(MONTH(EDATE(bookings!C3,-3))/3,0)",
  "A4": "=bookings!A4",
  "B4": "=ROUNDUP(MONTH(bookings!C4)/3,0)",
  "C4": "=YEAR(EDATE(bookings!C4,9))",
  "D4": "=ROUNDUP(MONTH(EDATE(bookings!C4,-3))/3,0)",
  "A5": "=bookings!A5",
  "B5": "=ROUNDUP(MONTH(bookings!C5)/3,0)",
  "C5": "=YEAR(EDATE(bookings!C5,9))",
  "D5": "=ROUNDUP(MONTH(EDATE(bookings!C5,-3))/3,0)",
  "A6": "=bookings!A6",
  "B6": "=ROUNDUP(MONTH(bookings!C6)/3,0)",
  "C6": "=YEAR(EDATE(bookings!C6,9))",
  "D6": "=ROUNDUP(MONTH(EDATE(bookings!C6,-3))/3,0)",
  "A7": "=bookings!A7",
  "B7": "=ROUNDUP(MONTH(bookings!C7)/3,0)",
  "C7": "=YEAR(EDATE(bookings!C7,9))",
  "D7": "=ROUNDUP(MONTH(EDATE(bookings!C7,-3))/3,0)",
  "A8": "=bookings!A8",
  "B8": "=ROUNDUP(MONTH(bookings!C8)/3,0)",
  "C8": "=YEAR(EDATE(bookings!C8,9))",
  "D8": "=ROUNDUP(MONTH(EDATE(bookings!C8,-3))/3,0)",
  "A9": "=bookings!A9",
  "B9": "=ROUNDUP(MONTH(bookings!C9)/3,0)",
  "C9": "=YEAR(EDATE(bookings!C9,9))",
  "D9": "=ROUNDUP(MONTH(EDATE(bookings!C9,-3))/3,0)",
  "A10": "=bookings!A10",
  "B10": "=ROUNDUP(MONTH(bookings!C10)/3,0)",
  "C10": "=YEAR(EDATE(bookings!C10,9))",
  "D10": "=ROUNDUP(MONTH(EDATE(bookings!C10,-3))/3,0)",
  "A11": "=bookings!A11",
  "B11": "=ROUNDUP(MONTH(bookings!C11)/3,0)",
  "C11": "=YEAR(EDATE(bookings!C11,9))",
  "D11": "=ROUNDUP(MONTH(EDATE(bookings!C11,-3))/3,0)",
  "A12": "=bookings!A12",
  "B12": "=ROUNDUP(MONTH(bookings!C12)/3,0)",
  "C12": "=YEAR(EDATE(bookings!C12,9))",
  "D12": "=ROUNDUP(MONTH(EDATE(bookings!C12,-3))/3,0)",
  "A13": "=bookings!A13",
  "B13": "=ROUNDUP(MONTH(bookings!C13)/3,0)",
  "C13": "=YEAR(EDATE(bookings!C13,9))",
  "D13": "=ROUNDUP(MONTH(EDATE(bookings!C13,-3))/3,0)",
  "A14": "=bookings!A14",
  "B14": "=ROUNDUP(MONTH(bookings!C14)/3,0)",
  "C14": "=YEAR(EDATE(bookings!C14,9))",
  "D14": "=ROUNDUP(MONTH(EDATE(bookings!C14,-3))/3,0)",
  "A15": "=bookings!A15",
  "B15": "=ROUNDUP(MONTH(bookings!C15)/3,0)",
  "C15": "=YEAR(EDATE(bookings!C15,9))",
  "D15": "=ROUNDUP(MONTH(EDATE(bookings!C15,-3))/3,0)",
  "A16": "=bookings!A16",
  "B16": "=ROUNDUP(MONTH(bookings!C16)/3,0)",
  "C16": "=YEAR(EDATE(bookings!C16,9))",
  "D16": "=ROUNDUP(MONTH(EDATE(bookings!C16,-3))/3,0)"
}
```

## Lỗi thường gặp

- Dùng INT(MONTH/3)+1 -> tháng 3, 6, 9 và 12 bị nhảy sang quý sau
- Dùng YEAR(check_in) -> từ tháng 4 kỳ lưu trú thuộc năm tài chính kết thúc vào tháng 3 năm sau
- Dời ngày tới trước 3 tháng -> tháng 4 phải thành tháng 1, nên dời lùi 3 tháng

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
