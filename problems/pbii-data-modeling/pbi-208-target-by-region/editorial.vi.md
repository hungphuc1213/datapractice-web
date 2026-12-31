## Hướng dẫn giải

`VALUES ( dim_customer[region] )` là danh sách vùng đang thấy trong ô. `TREATAS` áp danh sách đó lên `fact_target[region]` như thể có quan hệ. Vùng *Unknown* có doanh thu nhưng không có chỉ tiêu, nên ô chỉ tiêu để trống là đúng thực tế. Khi nhiều measure cần mối nối này, về lâu dài nên tạo bảng `dim_region` nhỏ nối với cả hai phía.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Target =
CALCULATE (
    SUM ( fact_target[target_amount] ),
    TREATAS ( VALUES ( dim_customer[region] ), fact_target[region] )
)

Achievement % = DIVIDE ( [Revenue], [Target] )
```

## Lỗi hay gặp

- Không có mối nối vùng với chỉ tiêu: dòng nào cũng hiện chỉ tiêu toàn công ty
