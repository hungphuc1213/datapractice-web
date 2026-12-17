## Hướng dẫn giải

Ở mỗi dòng của visual, `dim_customer[region]` lọc bảng `dim_customer`; relationship `dim_customer[customer_id]` (1) → `fact_orders[customer_id]` (*) đưa bộ lọc sang bảng đơn hàng, và `SUM` chỉ cộng doanh số của vùng đó.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )
```

## Lỗi hay gặp

- Lấy trung bình thay vì tổng
