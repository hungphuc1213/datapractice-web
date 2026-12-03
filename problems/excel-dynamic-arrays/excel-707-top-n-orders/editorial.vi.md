## Cách làm

1. `TAKE(mảng, số_dòng)` giữ n dòng đầu của mảng (n âm = các dòng cuối).
2. Các hàm lồng nhau: `SORT` bên trong chạy trước, `TAKE` cắt kết quả của nó.
3. `=TAKE(SORT(sales!A2:E21,5,-1),settings!$C$2)` ở A2.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=TAKE(SORT(sales!A2:E21,5,-1),settings!$C$2)"
}
```

## Lỗi thường gặp

- Sắp tăng dần -> TAKE sẽ lấy các đơn nhỏ nhất
- Gõ tay 3 -> số đơn cần hiển thị là settings!C2 và thay đổi giữa các test
- Lấy các dòng đầu trước khi sắp xếp -> đó là các đơn đầu sheet, không phải đơn lớn nhất

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
