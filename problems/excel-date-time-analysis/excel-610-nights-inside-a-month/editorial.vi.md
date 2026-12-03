## Cách làm

1. Phần chồng lấn của hai giai đoạn = (ngày kết thúc sớm hơn) − (ngày bắt đầu muộn hơn), và bằng 0 nếu âm.
2. Tháng chạy từ `settings!$C$2` tới `EOMONTH(settings!$C$2,0)+1` (điểm cuối không tính, giống check_out).
3. `=MAX(0,MIN(bookings!D2,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C2,settings!$C$2))`, rồi doanh thu = `B2*bookings!E2`.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=bookings!A2",
  "B2": "=MAX(0,MIN(bookings!D2,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C2,settings!$C$2))",
  "C2": "=B2*bookings!E2",
  "A3": "=bookings!A3",
  "B3": "=MAX(0,MIN(bookings!D3,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C3,settings!$C$2))",
  "C3": "=B3*bookings!E3",
  "A4": "=bookings!A4",
  "B4": "=MAX(0,MIN(bookings!D4,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C4,settings!$C$2))",
  "C4": "=B4*bookings!E4",
  "A5": "=bookings!A5",
  "B5": "=MAX(0,MIN(bookings!D5,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C5,settings!$C$2))",
  "C5": "=B5*bookings!E5",
  "A6": "=bookings!A6",
  "B6": "=MAX(0,MIN(bookings!D6,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C6,settings!$C$2))",
  "C6": "=B6*bookings!E6",
  "A7": "=bookings!A7",
  "B7": "=MAX(0,MIN(bookings!D7,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C7,settings!$C$2))",
  "C7": "=B7*bookings!E7",
  "A8": "=bookings!A8",
  "B8": "=MAX(0,MIN(bookings!D8,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C8,settings!$C$2))",
  "C8": "=B8*bookings!E8",
  "A9": "=bookings!A9",
  "B9": "=MAX(0,MIN(bookings!D9,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C9,settings!$C$2))",
  "C9": "=B9*bookings!E9",
  "A10": "=bookings!A10",
  "B10": "=MAX(0,MIN(bookings!D10,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C10,settings!$C$2))",
  "C10": "=B10*bookings!E10",
  "A11": "=bookings!A11",
  "B11": "=MAX(0,MIN(bookings!D11,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C11,settings!$C$2))",
  "C11": "=B11*bookings!E11",
  "A12": "=bookings!A12",
  "B12": "=MAX(0,MIN(bookings!D12,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C12,settings!$C$2))",
  "C12": "=B12*bookings!E12",
  "A13": "=bookings!A13",
  "B13": "=MAX(0,MIN(bookings!D13,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C13,settings!$C$2))",
  "C13": "=B13*bookings!E13",
  "A14": "=bookings!A14",
  "B14": "=MAX(0,MIN(bookings!D14,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C14,settings!$C$2))",
  "C14": "=B14*bookings!E14",
  "A15": "=bookings!A15",
  "B15": "=MAX(0,MIN(bookings!D15,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C15,settings!$C$2))",
  "C15": "=B15*bookings!E15",
  "A16": "=bookings!A16",
  "B16": "=MAX(0,MIN(bookings!D16,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C16,settings!$C$2))",
  "C16": "=B16*bookings!E16"
}
```

## Lỗi thường gặp

- Bắt đầu đếm từ check_in -> các đêm trước ngày 1 của tháng bị tính vào
- Cắt ở EOMONTH không cộng 1 -> mất đêm của ngày cuối tháng
- Thiếu MAX(0, …) -> kỳ ở nằm ngoài tháng cho số đêm âm

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
