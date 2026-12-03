## Cách làm

1. Các tổng: `SUM` đúng các dòng cần. Quý 4 = ba dòng cuối của năm.
2. Tháng tốt nhất: `MATCH(MAX(monthly!$D$2:$D$13),monthly!$D$2:$D$13,0)` tìm dòng, `INDEX(monthly!$A$2:$A$13, …)` trả về tháng (định dạng là ngày).
3. Tỷ lệ cả năm là tỷ số giữa các tổng cả năm: `=ROUND(SUM(orders)/SUM(visitors),4)`.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=SUM(monthly!$D$2:$D$13)",
  "B2": "=SUM(monthly!$D$11:$D$13)",
  "C2": "=INDEX(monthly!$A$2:$A$13,MATCH(MAX(monthly!$D$2:$D$13),monthly!$D$2:$D$13,0))",
  "D2": "=ROUND(SUM(monthly!$C$2:$C$13)/SUM(monthly!$B$2:$B$13),4)"
}
```

## Lỗi thường gặp

- Cộng dòng 2-4 -> đó là tháng 1-3; quý 4 là dòng 11-13
- Trả về MAX(revenue) -> đó là doanh thu cao nhất, không phải tháng xảy ra
- Lấy trung bình 12 tỷ lệ tháng -> tháng vắng nặng ký như tháng đông; phải chia các tổng cả năm

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
