## Hướng dẫn giải

Tỷ lệ của các tổng tính theo quy mô từng đơn. Đừng lấy trung bình margin của từng dòng. Định dạng % chỉ là cách hiển thị: measure trả về 0.28 cho 28%.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Total Cost = SUM ( fact_orders[cost_amount] )

Margin % = DIVIDE ( [Total Revenue] - [Total Cost], [Total Revenue] )
```

## Lỗi hay gặp

- Chia cho giá vốn (markup, không phải margin)
