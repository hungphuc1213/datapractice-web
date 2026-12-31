## Hướng dẫn giải

`TOTALYTD` được thiết kế để tính lại mỗi năm. Muốn cộng dồn qua mọi năm, hãy gỡ bộ lọc ngày bằng `ALL ( dim_date )` rồi tự viết điều kiện: mọi ngày tính đến ngày cuối của dòng. `LastDay` phải được lưu trước, vì sau `ALL` thì ngày lớn nhất sẽ là ngày cuối của cả bảng.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue to Date =
VAR LastDay = MAX ( dim_date[date] )
RETURN
    IF (
        NOT ISBLANK ( [Revenue] ),
        CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[date] <= LastDay )
    )
```

## Lỗi hay gặp

- TOTALYTD tính lại từ đầu mỗi tháng 1
- Lấy ngày cuối sau khi ALL đã gỡ bộ lọc: dòng nào cũng ra tổng chung
