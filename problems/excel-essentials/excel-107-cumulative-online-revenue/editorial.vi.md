## Cách làm

1. `B2`: `=SUM(weekly_sales!$B$2:B2)`. Điểm đầu `$B$2` tuyệt đối, điểm cuối `B2` tương đối.
2. Kéo xuống dòng 3, công thức thành `SUM(weekly_sales!$B$2:B3)`: mỗi dòng vùng dài thêm một tuần.
3. Kiểm tra: dòng cuối phải bằng `SUM` của cả cột.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=weekly_sales!A2",
  "B2": "=SUM(weekly_sales!$B$2:B2)",
  "A3": "=weekly_sales!A3",
  "B3": "=SUM(weekly_sales!$B$2:B3)",
  "A4": "=weekly_sales!A4",
  "B4": "=SUM(weekly_sales!$B$2:B4)",
  "A5": "=weekly_sales!A5",
  "B5": "=SUM(weekly_sales!$B$2:B5)",
  "A6": "=weekly_sales!A6",
  "B6": "=SUM(weekly_sales!$B$2:B6)",
  "A7": "=weekly_sales!A7",
  "B7": "=SUM(weekly_sales!$B$2:B7)",
  "A8": "=weekly_sales!A8",
  "B8": "=SUM(weekly_sales!$B$2:B8)",
  "A9": "=weekly_sales!A9",
  "B9": "=SUM(weekly_sales!$B$2:B9)"
}
```

## Lỗi thường gặp

- Khóa cả hai đầu ($B$2:$B$9) -> dòng nào cũng hiện tổng cả quý
- Không khóa điểm đầu (B2:B2) -> khi kéo xuống, mỗi dòng chỉ cộng tuần của chính nó
- Cộng tới dòng trước ($B$1:B1) -> tuần nào cũng thiếu doanh thu của chính nó, tuần 1 ra 0

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
