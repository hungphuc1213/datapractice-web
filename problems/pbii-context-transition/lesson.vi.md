# Iterator và context transition

UrbanCart thưởng cho mỗi quản lý ngành hàng 2% phần doanh thu vượt 100 triệu. Báo cáo ghi đúng năm khoản thưởng, nhưng dòng Total hiện 28,6 triệu trong khi cộng tay chỉ được 20,6 triệu. Bộ phận tính lương trả lại file. Không có công thức nào viết sai cú pháp, chỉ là dòng Total trả lời một câu hỏi khác.

Bài này giải thích hai cơ chế đứng sau tình huống đó: **iterator** (các hàm đi qua từng dòng) và **context transition** (cách một dòng trở thành bộ lọc).

## 1. Iterator: tính trên từng dòng rồi mới gộp

Các hàm có đuôi X như `SUMX`, `AVERAGEX`, `MAXX` nhận hai thứ: một bảng, và một phép tính cho mỗi dòng của bảng đó.

```dax
Gross Sales =
SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] )
```

Hàm đi qua từng đơn, nhân số lượng với đơn giá, rồi cộng các kết quả lại. `SUM ( quantity ) * SUM ( unit_price )` cho ra một con số vô nghĩa, vì nó nhân tổng với tổng.

Chọn bảng nào cũng chính là chọn **mức chi tiết** của phép tính. Lấy ngành Beauty, năm 2025, làm ví dụ:

| Công thức | Trả lời câu hỏi | Kết quả |
|---|---|---|
| `AVERAGEX ( fact_orders, fact_orders[sales_amount] )` lọc đơn Completed | Một đơn trung bình bao nhiêu? | 638.494 |
| `AVERAGEX ( VALUES ( dim_date[month] ), [Revenue] )` | Một tháng trung bình bao nhiêu? | 19.261.250 |

Cùng một hàm, khác bảng, ra hai con số chênh nhau 30 lần.

## 2. Context transition: khi dòng trở thành bộ lọc

Trong `AVERAGEX ( VALUES ( dim_date[month] ), … )`, hàm đi qua 12 tháng. Khi đứng ở tháng 3, có phải phép tính bên trong chỉ thấy dữ liệu tháng 3? Còn tùy cách bạn viết.

![Measure nhìn thấy dòng hiện tại](/lessons/pbii-context-transition/transition.vi.svg)

Đứng ở một dòng (row context) không tự động lọc dữ liệu. `SUM` viết trực tiếp vẫn cộng cả năm, lần nào cũng như nhau. `CALCULATE` thì lấy giá trị của dòng hiện tại và biến nó thành bộ lọc. Việc chuyển đổi này gọi là **context transition**.

Mỗi khi bạn gọi một measure, DAX tự bọc nó trong `CALCULATE`. Vì vậy hai cách viết sau cho cùng kết quả:

```dax
Best Month Revenue = MAXX ( VALUES ( dim_date[month] ), [Revenue] )

Best Month Revenue =
MAXX (
    VALUES ( dim_date[month] ),
    CALCULATE ( SUM ( fact_orders[sales_amount] ), fact_orders[status] = "Completed" )
)
```

Quy tắc dễ nhớ: bên trong iterator, hãy gọi measure có sẵn. Nếu phải viết trực tiếp một phép tổng hợp, đừng quên `CALCULATE`.

> [!WARNING] Biến không đổi theo dòng
>
> `VAR` được tính một lần, tại nơi nó được khai báo. Nếu bạn viết `VAR R = [Revenue]` bên ngoài `AVERAGEX` rồi dùng `R` bên trong, mọi tháng đều nhận cùng một số. Muốn giá trị thay đổi theo dòng thì khai báo biến bên trong iterator.

## 3. Dòng Total không phải là phép cộng

Dòng Total của visual không cộng các dòng phía trên. Nó tính lại measure, lần này không có bộ lọc ngành hàng.

![Hai cách tính dòng tổng của tiền thưởng](/lessons/pbii-context-transition/bonus-total.vi.svg)

Với `Revenue`, hai cách cho cùng kết quả nên không ai nhận ra. Với tiền thưởng có ngưỡng 100 triệu thì khác: công thức chỉ trừ ngưỡng một lần trên doanh thu cả công ty. Cách sửa là yêu cầu DAX tính theo từng ngành rồi mới cộng:

```dax
Bonus =
SUMX (
    VALUES ( dim_product[category] ),
    MAX ( [Revenue] - 100000000, 0 ) * 0.02
)
```

Ở dòng Beauty, `VALUES` trả về một ngành nên kết quả không đổi. Ở dòng Total, nó trả về năm ngành và `SUMX` cộng năm khoản thưởng.

Không phải lúc nào dòng Total cũng cần bằng tổng các dòng. Tỷ lệ phần trăm và số khách hàng duy nhất thì không cộng được. Trước khi sửa, hãy hỏi người dùng họ mong dòng đó trả lời câu hỏi nào.

## 4. Trung bình có trọng số

Phòng tài chính hỏi UrbanCart đang giảm giá bao nhiêu phần trăm. `AVERAGE` của `discount_pct` xem đơn 200.000 và đơn 20 triệu như nhau. Cách đúng là lấy tổng tiền giảm chia cho tổng tiền trước khi giảm:

```dax
Weighted Discount % =
DIVIDE (
    SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] * fact_orders[discount_pct] / 100 ),
    SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] )
)
```

Ở Electronics, trung bình cộng là 5,6% còn có trọng số là 5,0%: các đơn giá trị lớn được giảm ít hơn. Ở Home & Kitchen thì ngược lại, 5,7% so với 6,0%.

## 5. KEEPFILTERS: thêm bộ lọc thay vì thay thế

Bộ lọc trong `CALCULATE` **thay thế** bộ lọc có sẵn trên cùng cột. Bạn muốn một cột chỉ hiện doanh thu năm 2026 của Electronics và Fashion:

| category | Viết `IN { … }` thông thường | Có `KEEPFILTERS` |
|---|---|---|
| Beauty | 337.383.750 | |
| Electronics | 337.383.750 | 240.398.500 |
| Fashion | 337.383.750 | 96.985.250 |
| Total | 337.383.750 | 337.383.750 |

Ở cột giữa, ngành của dòng bị thay bằng danh sách hai ngành nên mọi dòng giống nhau. `KEEPFILTERS` giữ cả hai điều kiện và lấy phần giao. Beauty không nằm trong danh sách nên để trống.

```dax
Focus Revenue =
CALCULATE (
    [Revenue],
    KEEPFILTERS ( dim_product[category] IN { "Electronics", "Fashion" } )
)
```

> [!TRY]
>
> Bạn muốn đếm số khách chi nhiều hơn mức trung bình. Công thức dưới đây luôn trả về ô trống. Lỗi ở đâu?
>
> ```dax
> Customers above Avg =
> COUNTROWS (
>     FILTER (
>         VALUES ( fact_orders[customer_id] ),
>         [Revenue] > [Avg Revenue per Customer]
>     )
> )
> ```

> [!ANSWER]
>
> Cả hai measure đều bị context transition. Khi `FILTER` đứng ở khách C0598, `[Avg Revenue per Customer]` cũng chỉ được tính trên C0598, nên bằng đúng doanh thu của khách này. Không số nào lớn hơn chính nó.
>
> Hãy tính mức trung bình một lần ở bên ngoài, rồi mới so sánh:
>
> ```dax
> Customers above Avg =
> VAR RegionAverage = [Avg Revenue per Customer]
> RETURN
>     COUNTROWS (
>         FILTER ( VALUES ( fact_orders[customer_id] ), [Revenue] > RegionAverage )
>     )
> ```
>
> Ở phần 2, biến đứng ngoài iterator là lỗi. Ở đây nó chính là cách sửa, vì mức trung bình *không được* thay đổi theo từng khách.

## Tóm lại

Iterator tính trên từng dòng của bảng bạn đưa vào, nên hãy chọn đúng mức chi tiết. Measure bên trong iterator tự lọc theo dòng hiện tại, còn `SUM` viết trực tiếp thì không. Dòng Total là một lần tính lại. Khi cần nó bằng tổng các dòng, dùng `SUMX` trên `VALUES`.
