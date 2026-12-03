## Cách làm

1. Một khoảng chứa D khi nó bắt đầu vào hoặc trước D và kết thúc sau D: hai điều kiện trên hai cột.
2. `=COUNTIFS(bookings!$C$2:$C$16,"<="&$A2,bookings!$D$2:$D$16,">"&$A2,bookings!$F$2:$F$16,"Confirmed")`.
3. Kéo xuống dòng 5; mỗi dòng đọc ngày của mình ở cột A.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "B2": "=COUNTIFS(bookings!$C$2:$C$16,\"<=\"&$A2,bookings!$D$2:$D$16,\">\"&$A2,bookings!$F$2:$F$16,\"Confirmed\")",
  "B3": "=COUNTIFS(bookings!$C$2:$C$16,\"<=\"&$A3,bookings!$D$2:$D$16,\">\"&$A3,bookings!$F$2:$F$16,\"Confirmed\")",
  "B4": "=COUNTIFS(bookings!$C$2:$C$16,\"<=\"&$A4,bookings!$D$2:$D$16,\">\"&$A4,bookings!$F$2:$F$16,\"Confirmed\")",
  "B5": "=COUNTIFS(bookings!$C$2:$C$16,\"<=\"&$A5,bookings!$D$2:$D$16,\">\"&$A5,bookings!$F$2:$F$16,\"Confirmed\")"
}
```

## Lỗi thường gặp

- Dùng "<"&ngày cho check_in -> khách tới trong ngày đó cũng ngủ lại
- Dùng ">="&ngày cho check_out -> khách trả phòng trong ngày đó không ngủ lại
- Đếm cả lượt bị hủy -> phòng của họ đang trống

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
