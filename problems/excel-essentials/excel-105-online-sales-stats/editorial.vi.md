## Cách làm

1. Cả bốn đáp án dùng cùng vùng `weekly_sales!B2:B9`.
2. `AVERAGE`, `MAX`, `MIN` và `COUNT` bỏ qua ô trống, đúng điều chủ cửa hàng muốn ở đây.
3. `COUNTA` đếm mọi ô không trống (kể cả chữ), nên sẽ đếm cả header nếu vùng bắt đầu từ dòng 1.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=ROUND(AVERAGE(weekly_sales!B2:B9),2)",
  "B2": "=MAX(weekly_sales!B2:B9)",
  "C2": "=MIN(weekly_sales!B2:B9)",
  "D2": "=COUNT(weekly_sales!B2:B9)"
}
```

## Lỗi thường gặp

- Chia tổng cho 8 -> tuần đóng cửa (ô trống) kéo trung bình xuống; AVERAGE tự bỏ qua ô trống
- Dùng dòng 2-8 cho MAX / MIN -> bỏ qua tuần cuối (dòng 9)
- Đếm bằng COUNTA từ dòng 1 -> header bị đếm như một tuần

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
