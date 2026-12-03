## Cách làm

1. `LET(tên, giá_trị, phép_tính)` đặt tên cho một kết quả trung gian bên trong một công thức.
2. `f` = mảng TRUE/FALSE `sales!C2:C21=settings!$A$2`; rồi `SUM(FILTER(sales!E2:E21,f))` và `SUM(FILTER(sales!D2:D21,f))`.
3. B2: `=LET(f,sales!C2:C21=settings!$A$2,ROUND(SUM(FILTER(sales!E2:E21,f))/SUM(FILTER(sales!D2:D21,f)),2))`.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=settings!$A$2",
  "B2": "=LET(f,sales!C2:C21=settings!$A$2,ROUND(SUM(FILTER(sales!E2:E21,f))/SUM(FILTER(sales!D2:D21,f)),2))"
}
```

## Lỗi thường gặp

- Lấy trung bình amount/tickets theo từng đơn -> đơn 1 vé nặng ký như đơn 8 vé; phải chia hai tổng
- Dùng mọi đơn -> chỉ tính các đơn của thành phố đó
- Không làm tròn -> giá hiển thị tới cent

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
