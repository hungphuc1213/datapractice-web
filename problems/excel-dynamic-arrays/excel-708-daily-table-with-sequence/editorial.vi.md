## Cách làm

1. `SEQUENCE(số_dòng, số_cột, bắt_đầu, bước)` tạo dãy số; ngày là số nên nó tạo ra các ngày.
2. `LET(d, SEQUENCE(settings!$E$2,1,settings!$D$2,1), …)` đặt tên cho danh sách ngày.
3. `=LET(d,SEQUENCE(settings!$E$2,1,settings!$D$2,1),HSTACK(d,SUMIFS(sales!E2:E21,sales!F2:F21,d)))` ở A2: mỗi ngày một doanh thu (0 nếu ngày đó không có đơn).

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=LET(d,SEQUENCE(settings!$E$2,1,settings!$D$2,1),HSTACK(d,SUMIFS(sales!E2:E21,sales!F2:F21,d)))"
}
```

## Lỗi thường gặp

- Dùng SEQUENCE(days) -> nó đếm 1, 2, 3…; phải bắt đầu từ ngày ở settings!D2
- Gõ tay 7 ngày -> số ngày là settings!E2 và thay đổi giữa các test
- Đếm số đơn (COUNTIFS) -> bảng hiển thị doanh thu, tức tổng số tiền

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
