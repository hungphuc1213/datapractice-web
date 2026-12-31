## Hướng dẫn giải

`SAMEPERIODLASTYEAR` giữ nguyên ngày trong tháng nhưng đổi thứ trong tuần. `DATEADD` lùi 364 ngày thì giữ được thứ trong tuần. Dùng cách đầu cho tháng và quý, cách sau cho số liệu theo ngày. Những dịp thay đổi theo năm như Tết cần một bảng đối chiếu riêng, vì cả hai công thức đều không biết.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue 52W Ago =
CALCULATE ( [Revenue], DATEADD ( dim_date[date], -364, DAY ) )
```

## Lỗi hay gặp

- Cùng ngày nhưng khác thứ trong tuần
