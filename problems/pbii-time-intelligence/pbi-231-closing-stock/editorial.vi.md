## Hướng dẫn giải

Tồn kho là số dư: cộng theo ngành hàng thì được, cộng theo thời gian thì không. `LASTNONBLANK` tìm ngày cuối cùng có giá trị, và `CALCULATE` chỉ giữ lại ngày đó. Dùng `LASTDATE` là chưa đủ: ở dòng Total nó trả về 31/12/2026, ngày không có số đếm nào. Số dư ngân hàng và số nhân viên cũng tính theo cách này.

## Lời giải mẫu

```dax
Closing Stock =
CALCULATE (
    SUM ( fact_stock[stock_units] ),
    LASTNONBLANK ( dim_date[date], CALCULATE ( SUM ( fact_stock[stock_units] ) ) )
)
```

## Lỗi hay gặp

- Cộng cả ba lần đếm trong quý
- LASTDATE lấy ngày cuối trên lịch, ngày đó có thể không có số đếm
