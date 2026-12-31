## Hướng dẫn giải

`EDATE` lùi hai tháng từ ngày **đầu** tháng nên khoảng ngày luôn gồm ba tháng trọn vẹn. `DATESINPERIOD ( …, MAX ( dim_date[date] ), -3, MONTH )` thì lùi từ ngày **cuối**: từ 28/2 về tới 28/11, nên ngày 29 và 30/11 lọt vào và thành tháng thứ tư. Sau đó `AVERAGEX` cho mỗi tháng một giá trị. Hãy dùng `month_start` thay vì `month`: số 12 có trong năm nào cũng được, còn ngày đầu tháng chỉ đúng một tháng của một năm. Thiếu `IF` thì tháng 7/2026 vẫn hiện trung bình của tháng 5 và tháng 6.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue 3M Avg =
VAR Last3Months =
    DATESBETWEEN (
        dim_date[date],
        EDATE ( MIN ( dim_date[date] ), -2 ),
        MAX ( dim_date[date] )
    )
RETURN
    IF (
        NOT ISBLANK ( [Revenue] ),
        CALCULATE ( AVERAGEX ( VALUES ( dim_date[month_start] ), [Revenue] ), Last3Months )
    )
```

## Lỗi hay gặp

- Ra tổng ba tháng chứ không phải trung bình
- Tháng chưa tới vẫn bị điền số cũ
- Lùi từ ngày cuối tháng: tháng 2, 4 và 6 dính thêm ngày của tháng thứ tư
