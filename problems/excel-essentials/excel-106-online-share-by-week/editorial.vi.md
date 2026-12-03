## Cách làm

1. `B2`: `=ROUND(weekly_sales!B2/SUM(weekly_sales!$B$2:$B$9),4)`.
2. `weekly_sales!B2` để tương đối (phải đi theo dòng), vùng tổng để tuyệt đối.
3. Kéo xuống; 8 tỷ trọng cộng lại bằng 1 (100%), xê dịch chút do làm tròn.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=weekly_sales!A2",
  "B2": "=ROUND(weekly_sales!B2/SUM(weekly_sales!$B$2:$B$9),4)",
  "A3": "=weekly_sales!A3",
  "B3": "=ROUND(weekly_sales!B3/SUM(weekly_sales!$B$2:$B$9),4)",
  "A4": "=weekly_sales!A4",
  "B4": "=ROUND(weekly_sales!B4/SUM(weekly_sales!$B$2:$B$9),4)",
  "A5": "=weekly_sales!A5",
  "B5": "=ROUND(weekly_sales!B5/SUM(weekly_sales!$B$2:$B$9),4)",
  "A6": "=weekly_sales!A6",
  "B6": "=ROUND(weekly_sales!B6/SUM(weekly_sales!$B$2:$B$9),4)",
  "A7": "=weekly_sales!A7",
  "B7": "=ROUND(weekly_sales!B7/SUM(weekly_sales!$B$2:$B$9),4)",
  "A8": "=weekly_sales!A8",
  "B8": "=ROUND(weekly_sales!B8/SUM(weekly_sales!$B$2:$B$9),4)",
  "A9": "=weekly_sales!A9",
  "B9": "=ROUND(weekly_sales!B9/SUM(weekly_sales!$B$2:$B$9),4)"
}
```

## Lỗi thường gặp

- Chia cho tổng online + trực tiếp -> đề hỏi tỷ trọng trong doanh thu online thôi
- Quên $ ở vùng tổng -> SUM(B2:B9) trượt thành B3:B10, B4:B11... nên các tỷ trọng không cộng lại thành 100%
- Nhân với 100 -> giữ số thập phân (0.1234); định dạng % chỉ là cách hiển thị

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
