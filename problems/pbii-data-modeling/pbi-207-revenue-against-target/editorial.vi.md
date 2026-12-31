## Hướng dẫn giải

Đừng nối trực tiếp hai bảng fact. Cả hai đều nối với `dim_date`, nên một tháng trên dòng sẽ lọc từng bảng theo đường riêng. Từ tháng 7 chưa có doanh thu: `Achievement %` để trống chứ không phải 0, vì `DIVIDE` trả về trống khi tử số trống.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Target = SUM ( fact_target[target_amount] )

Achievement % = DIVIDE ( [Revenue], [Target] )
```

## Lỗi hay gặp

- Đảo ngược tử số và mẫu số
- Revenue tính cả đơn hủy và đơn trả
