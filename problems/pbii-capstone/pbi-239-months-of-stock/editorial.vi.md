## Hướng dẫn giải

Bài này ghép hai loại số khác nhau. Tồn kho là số dư nên lấy lần đếm cuối. Số lượng bán là dòng chảy nên phải cộng theo thời gian. Mốc kết thúc phải là ngày có đơn cuối cùng. `MAX ( dim_date[date] )` là 31/12/2026, lùi mười hai tháng từ đó chỉ có sáu tháng bán hàng. Ở đây dùng `DATESINPERIOD` được, vì 30/6 lùi mười hai tháng vẫn là 30/6, nên cửa sổ bắt đầu đúng ngày 1/7.

## Lời giải mẫu

```dax
Closing Stock =
CALCULATE (
    SUM ( fact_stock[stock_units] ),
    LASTNONBLANK ( dim_date[date], CALCULATE ( SUM ( fact_stock[stock_units] ) ) ),
    TREATAS ( VALUES ( dim_product[category] ), fact_stock[category] )
)

Avg Monthly Units =
VAR LastOrder = CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )
RETURN
    CALCULATE (
        SUM ( fact_orders[quantity] ),
        fact_orders[status] = "Completed",
        DATESINPERIOD ( dim_date[date], LastOrder, -12, MONTH )
    ) / 12

Months of Cover = DIVIDE ( [Closing Stock], [Avg Monthly Units] )

Purchasing =
SWITCH (
    TRUE (),
    [Months of Cover] > 24, "Stop buying",
    [Months of Cover] > 12, "Buy less",
    "Keep buying"
)
```

## Lỗi hay gặp

- Cửa sổ kết thúc ngày 31/12/2026: chỉ có sáu tháng bán hàng mà vẫn chia 12
- Cộng sáu lần đếm của cùng một lô hàng
- Tính cả đơn hủy và đơn trả là đã bán
