## Hướng dẫn giải

Tỷ lệ để trống không có nghĩa là "Behind", nhưng `BLANK () >= 0.95` là sai nên `SWITCH` rơi xuống đáp án cuối. Hãy xét trường hợp thiếu chỉ tiêu trước tiên. `FORMAT` trả về text: hợp với tiêu đề, nhưng không dùng cho cột cần sắp xếp hoặc cộng. Dùng `Headline` ở Format > Title > fx, và viết một measure tương tự trả về mã màu cho conditional formatting.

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

Status =
SWITCH (
    TRUE (),
    ISBLANK ( [Target] ), "No target",
    [Achievement %] >= 1, "On target",
    [Achievement %] >= 0.95, "Close",
    "Behind"
)

Headline =
VAR Region = SELECTEDVALUE ( dim_customer[region] )
RETURN
    IF (
        ISBLANK ( [Target] ),
        Region & ": no target",
        Region & ": " & FORMAT ( [Achievement %], "0.0%" ) & " of target"
    )
```

## Lỗi hay gặp

- Vùng không có chỉ tiêu bị báo là Behind
- Xét mốc thấp trước: không vùng nào được On target
