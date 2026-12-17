## Hướng dẫn giải

Các bộ lọc cộng dồn: bộ lọc status bên trong `[Revenue]`, bộ lọc kênh của `App Revenue` và năm của visual. Bộ lọc trên cột của dimension đi tới bảng đơn hàng qua relationship.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

App Revenue =
CALCULATE ( [Revenue], dim_channel[channel_name] = "App" )
```

## Lỗi hay gặp

- Dùng Total Revenue làm gốc (mọi status)
