## Cách làm

1. `AVERAGEIFS` bỏ qua ô trống của vùng lấy trung bình, nên chỉ tính các giao dịch có giảm giá.
2. `=ROUND(AVERAGEIFS(sales!$I$2:$I$31,sales!$E$2:$E$31,$A2),4)`.
3. Khi không có dòng nào khớp, AVERAGEIFS chia cho 0: bọc trong `IFERROR(…,0)` rồi kéo xuống.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "B2": "=IFERROR(ROUND(AVERAGEIFS(sales!$I$2:$I$31,sales!$E$2:$E$31,$A2),4),0)",
  "B3": "=IFERROR(ROUND(AVERAGEIFS(sales!$I$2:$I$31,sales!$E$2:$E$31,$A3),4),0)",
  "B4": "=IFERROR(ROUND(AVERAGEIFS(sales!$I$2:$I$31,sales!$E$2:$E$31,$A4),4),0)"
}
```

## Lỗi thường gặp

- Chia cho mọi giao dịch của dòng -> ô trống nghĩa là không giảm giá, không được kéo trung bình xuống
- Lấy trung bình cả cột -> trung bình phải theo từng dòng sản phẩm
- Không bắt lỗi -> dòng không có giảm giá nào hiện #DIV/0! thay vì 0

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
