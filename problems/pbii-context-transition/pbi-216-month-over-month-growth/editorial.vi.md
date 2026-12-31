## Hướng dẫn giải

`VAR` được tính một lần ngay tại chỗ khai báo và không đổi nữa. Vì vậy `CALCULATE ( ThisMonth, DATEADD ( … ) )` vẫn trả về tháng này, và tăng trưởng luôn là 0%. Hãy dời thời gian trên **measure** rồi mới lưu kết quả. `IF` xử lý tháng 7: nếu không có nó, trống − tháng 6 sẽ thành −100%.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue PM = CALCULATE ( [Revenue], DATEADD ( dim_date[date], -1, MONTH ) )

MoM % =
VAR ThisMonth = [Revenue]
VAR LastMonth = [Revenue PM]
RETURN
    IF (
        NOT ISBLANK ( ThisMonth ),
        DIVIDE ( ThisMonth - LastMonth, LastMonth )
    )
```

## Lỗi hay gặp

- VAR không đổi theo CALCULATE: tháng trước bằng đúng tháng này
- Tháng chưa có đơn hiện -100%
