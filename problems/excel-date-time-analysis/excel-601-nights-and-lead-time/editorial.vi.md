## Cách làm

1. Ngày là một số ngày, nên trừ hai ngày cho ra số ngày: `=bookings!D2-bookings!C2`.
2. Nếu kết quả hiển thị như ngày, đổi định dạng ô sang Number: giá trị vẫn đúng.
3. Doanh thu: `=B2*bookings!E2` dùng lại số đêm đã tính. Kéo B2:D2 xuống.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=bookings!A2",
  "B2": "=bookings!D2-bookings!C2",
  "C2": "=bookings!C2-bookings!B2",
  "D2": "=B2*bookings!E2",
  "A3": "=bookings!A3",
  "B3": "=bookings!D3-bookings!C3",
  "C3": "=bookings!C3-bookings!B3",
  "D3": "=B3*bookings!E3",
  "A4": "=bookings!A4",
  "B4": "=bookings!D4-bookings!C4",
  "C4": "=bookings!C4-bookings!B4",
  "D4": "=B4*bookings!E4",
  "A5": "=bookings!A5",
  "B5": "=bookings!D5-bookings!C5",
  "C5": "=bookings!C5-bookings!B5",
  "D5": "=B5*bookings!E5",
  "A6": "=bookings!A6",
  "B6": "=bookings!D6-bookings!C6",
  "C6": "=bookings!C6-bookings!B6",
  "D6": "=B6*bookings!E6",
  "A7": "=bookings!A7",
  "B7": "=bookings!D7-bookings!C7",
  "C7": "=bookings!C7-bookings!B7",
  "D7": "=B7*bookings!E7",
  "A8": "=bookings!A8",
  "B8": "=bookings!D8-bookings!C8",
  "C8": "=bookings!C8-bookings!B8",
  "D8": "=B8*bookings!E8",
  "A9": "=bookings!A9",
  "B9": "=bookings!D9-bookings!C9",
  "C9": "=bookings!C9-bookings!B9",
  "D9": "=B9*bookings!E9",
  "A10": "=bookings!A10",
  "B10": "=bookings!D10-bookings!C10",
  "C10": "=bookings!C10-bookings!B10",
  "D10": "=B10*bookings!E10",
  "A11": "=bookings!A11",
  "B11": "=bookings!D11-bookings!C11",
  "C11": "=bookings!C11-bookings!B11",
  "D11": "=B11*bookings!E11",
  "A12": "=bookings!A12",
  "B12": "=bookings!D12-bookings!C12",
  "C12": "=bookings!C12-bookings!B12",
  "D12": "=B12*bookings!E12",
  "A13": "=bookings!A13",
  "B13": "=bookings!D13-bookings!C13",
  "C13": "=bookings!C13-bookings!B13",
  "D13": "=B13*bookings!E13",
  "A14": "=bookings!A14",
  "B14": "=bookings!D14-bookings!C14",
  "C14": "=bookings!C14-bookings!B14",
  "D14": "=B14*bookings!E14",
  "A15": "=bookings!A15",
  "B15": "=bookings!D15-bookings!C15",
  "C15": "=bookings!C15-bookings!B15",
  "D15": "=B15*bookings!E15",
  "A16": "=bookings!A16",
  "B16": "=bookings!D16-bookings!C16",
  "C16": "=bookings!C16-bookings!B16",
  "D16": "=B16*bookings!E16"
}
```

## Lỗi thường gặp

- Cộng thêm 1 vào số đêm -> ngày trả phòng không phải một đêm
- Tính booked_on − check_in -> thời gian đặt trước bị âm
- Viết rate*check_out-check_in không có ngoặc -> Excel nhân trước nên doanh thu khổng lồ

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
