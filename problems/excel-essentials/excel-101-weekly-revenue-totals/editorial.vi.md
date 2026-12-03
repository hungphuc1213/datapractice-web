## Cách làm

1. Công thức bắt đầu bằng `=`. `SUM(vùng)` cộng mọi số trong vùng: `weekly_sales!B2:B9` là cột B của sheet `weekly_sales`, dòng 2 đến 9 (bỏ header ở dòng 1).
2. Làm tương tự với cột C và D.
3. Tính doanh thu thuần từ các ô của sheet Answer: `=A2+B2-C2`. Khi một tổng thay đổi, doanh thu thuần đổi theo.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=SUM(weekly_sales!B2:B9)",
  "B2": "=SUM(weekly_sales!C2:C9)",
  "C2": "=SUM(weekly_sales!D2:D9)",
  "D2": "=A2+B2-C2"
}
```

## Lỗi thường gặp

- Chỉ cộng dòng 2-8 -> bỏ sót tuần cuối (dòng 9)
- Tính doanh thu thuần chỉ từ tổng online -> doanh thu trực tiếp cũng là doanh thu
- Cộng tiền hoàn trả vào doanh thu thuần -> tiền hoàn trả phải bị trừ

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
