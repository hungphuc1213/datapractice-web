## Cách làm

1. `SORT(mảng, cột_sắp, thứ_tự)`: `cột_sắp` là số thứ tự cột **trong mảng**, `thứ_tự` 1 = tăng dần, -1 = giảm dần.
2. `=SORT(sales!A2:E21,5,-1)` ở A2.
3. Dữ liệu gốc không bị thay đổi: bản sao đã sắp xếp nằm ở sheet Answer.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=SORT(sales!A2:E21,5,-1)"
}
```

## Lỗi thường gặp

- Sắp theo cột 4 -> đó là số vé; số tiền là cột thứ 5 của A:E
- Sắp tăng dần -> đơn lớn nhất phải đứng đầu (-1)
- Sắp sales!B2:E21 -> mất cột order_id và mọi cột bị lệch sang trái

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
