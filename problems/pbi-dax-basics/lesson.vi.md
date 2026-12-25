# DAX & evaluation context

Năm 2025, số đơn của UrbanCart tăng 27% nhưng giá trị đơn trung bình (AOV) giảm 13%. CEO hỏi AOV của cả hai năm là bao nhiêu. Một analyst lấy trung bình của hai năm và trả lời 1.100.967, trong khi báo cáo ghi 1.091.659. Báo cáo mới là con số đúng, và lý do nằm ở **evaluation context**, khái niệm quan trọng nhất của DAX.

![AOV theo năm và dòng tổng](/pbi/visual-116.webp)

Khi nắm được khái niệm này, bạn sẽ giải thích được vì sao mỗi ô trong bảng ra con số như vậy, biết lúc nào dùng measure, lúc nào dùng cột, và biết cách thay đổi phạm vi tính toán bằng `CALCULATE`.

## Measure và calculated column

| | Calculated column | Measure |
|---|---|---|
| Thời điểm tính | Khi refresh, lưu vào model | Khi visual truy vấn |
| Ngữ cảnh | Row context | Filter context |
| Chi phí | Tốn bộ nhớ | Tốn CPU lúc truy vấn |
| Dùng cho | Slicer, trục, phân nhóm | Mọi con số tổng hợp |

![Calculated column order_size: mỗi dòng có một giá trị](/pbi/dax-column.webp)

Muốn chọn nhanh, bạn tự hỏi mình cần giá trị này để làm gì. Nếu để lọc hoặc nhóm thì tạo cột. Nếu cần một con số thay đổi theo bộ lọc của người xem thì viết measure.

```dax
-- Calculated column
fact_orders[discount_amount] =
fact_orders[quantity] * fact_orders[unit_price] - fact_orders[sales_amount]

-- Measure
Units Sold = SUM ( fact_orders[quantity] )
```

Khi cột cần phân nhóm theo nhiều ngưỡng, bạn dùng `SWITCH ( TRUE (), … )`. Hàm xét từng điều kiện từ trên xuống và dừng ở điều kiện đúng đầu tiên, giống conditional column trong Power Query:

```dax
fact_orders[basket_type] =
SWITCH (
    TRUE (),
    fact_orders[quantity] >= 5, "Số lượng lớn",
    fact_orders[quantity] >= 2, "Nhiều sản phẩm",
    "Một sản phẩm"
)
```

Nếu đặt điều kiện `>= 2` lên đầu, đơn có 6 sản phẩm sẽ dừng ngay ở đó và nhóm "Số lượng lớn" không có đơn nào.

## Các hàm tổng hợp thường dùng

| Hàm | Trả về | Ví dụ |
|---|---|---|
| `SUM` | Tổng của một cột số | Doanh thu |
| `AVERAGE` | Trung bình, bỏ qua ô trống | Số sản phẩm mỗi đơn |
| `COUNTROWS` | Số dòng của bảng | Số đơn, vì mỗi dòng là một đơn |
| `DISTINCTCOUNT` | Số giá trị khác nhau của cột | Số khách đã mua |
| `DIVIDE` | Phép chia, để trống khi mẫu số bằng 0 | AOV, tỷ lệ hủy |

`COUNT` cũng đếm nhưng đếm số ô có giá trị. Một khách mua ba đơn sẽ được `COUNT ( fact_orders[customer_id] )` tính ba lần, còn `DISTINCTCOUNT` chỉ tính một lần.

## Mỗi ô nhìn thấy những dòng nào?

DAX có hai loại ngữ cảnh. **Row context** cho biết công thức đang đứng ở dòng nào, có trong calculated column và các hàm duyệt từng dòng như `SUMX`. **Filter context** cho biết công thức đang nhìn thấy những dòng nào, được tạo bởi hàng và cột của visual, slicer và `CALCULATE`.

![Một công thức, mỗi ô một filter context](/pbi/visual-113.webp)

Cùng một measure, ô `App` chỉ thấy đơn của kênh App, còn dòng Total thấy mọi đơn. Dòng Total được tính lại từ đầu trên toàn bộ dữ liệu, nó không cộng các dòng phía trên. Bạn xem ví dụ với số tròn cho dễ:

| Năm | Doanh thu | Số đơn | AOV |
|---|---|---|---|
| 2024 | 12.000 | 10 | 1.200 |
| 2025 | 20.000 | 20 | 1.000 |
| Total | 32.000 | 30 | 1.067 |

Trung bình của 1.200 và 1.000 là 1.100. Nhưng dòng Total lấy 32.000 chia 30 đơn và ra 1.067, vì năm 2025 có số đơn gấp đôi nên ảnh hưởng nhiều hơn. Đây chính là chỗ analyst ở đầu bài tính nhầm.

## Con số nào cộng được, con số nào không?

| Loại | Ví dụ | Cộng các dòng được không? |
|---|---|---|
| Additive | Doanh thu, số đơn | Được |
| Non-additive | AOV, Margin %, Cancellation Rate | Không, phải tính lại từ tử số và mẫu số |
| Distinct count | Số khách hàng | Không, một khách có thể mua ở cả hai năm |

![415 + 460 khách, nhưng tổng chỉ là 511](/pbi/visual-114.webp)

Trong hình, năm 2024 có 415 khách và năm 2025 có 460 khách, nhưng tổng chỉ là 511 vì nhiều người mua ở cả hai năm. Với các tỷ lệ cũng vậy, bạn phải lấy tổng tử số chia tổng mẫu số, đừng lấy trung bình các tỷ lệ.

## Xây measure theo tầng

Bạn viết các measure gốc trước, sau đó dùng chúng để tạo KPI:

```dax
Units Sold = SUM ( fact_orders[quantity] )
Total Orders = COUNTROWS ( fact_orders )
Units per Order = DIVIDE ( [Units Sold], [Total Orders] )
```

Khi định nghĩa của measure gốc thay đổi, các KPI phía trên tự cập nhật theo. Hàm `DIVIDE` trả về ô trống khi mẫu số bằng 0, nên visual không báo lỗi.

## Thay đổi bộ lọc bằng CALCULATE

`CALCULATE` tính một biểu thức sau khi điều chỉnh lại bộ lọc.

![Measure Cancelled Orders trên thanh công thức](/pbi/dax-measure.webp)

```dax
Returned Revenue =
CALCULATE ( SUM ( fact_orders[sales_amount] ), fact_orders[status] = "Returned" )
```

Nếu bộ lọc bạn thêm nằm ở cột khác với cột của visual, hai bộ lọc cùng có hiệu lực. Nếu nằm trên cùng một cột, bộ lọc trong `CALCULATE` thay thế bộ lọc của ô đó. Bảng dưới xét measure `Returned Revenue` trong một visual có mỗi kênh một dòng:

| Ô | Bộ lọc từ visual | Bộ lọc từ `CALCULATE` | Dòng được tính |
|---|---|---|---|
| App | channel = App | status = Returned | Đơn trả lại của App |
| Total | không có | status = Returned | Mọi đơn trả lại |

Bây giờ bạn đưa `status` lên dòng thay cho `channel`. Các dòng *Completed*, *Cancelled* và *Returned* đều hiện cùng một con số, là doanh thu của đơn trả lại. Lần đầu gặp, nhiều người tưởng Power BI bị lỗi, nhưng đó chính là quy tắc thay thế vừa nói. Khi muốn giữ cả hai bộ lọc, bạn dùng thêm `KEEPFILTERS`.

## Tính tỷ trọng với ALL

Để tính tỷ trọng, mẫu số phải bỏ bộ lọc của dòng nhưng vẫn giữ bộ lọc của trang, ví dụ năm đang chọn.

![Revenue All Regions giữ năm 2025, bỏ bộ lọc region](/pbi/all-regions.webp)

| Biểu thức | Bỏ bộ lọc nào |
|---|---|
| `ALL ( dim_customer[region] )` | Chỉ cột `region` |
| `ALL ( dim_customer )` | Mọi cột của `dim_customer` |
| `ALL ( fact_orders )` | Toàn bộ bộ lọc đi tới fact, kể cả năm |

Bạn nên chọn phạm vi hẹp nhất vừa đủ dùng. Để kiểm tra, cộng các dòng lại xem có đúng 100% không.

## So sánh theo thời gian

| Hàm | Ý nghĩa | Ví dụ ở dòng 03/2025 |
|---|---|---|
| `TOTALYTD` | Lũy kế từ đầu năm | 01/01 đến 31/03/2025 |
| `SAMEPERIODLASTYEAR` | Cùng kỳ năm trước | 03/2024 |
| `DATEADD ( …, -1, MONTH )` | Dịch theo khoảng tùy chọn | 02/2025 |

```dax
Orders YTD = TOTALYTD ( [Total Orders], dim_date[date] )
Orders LY = CALCULATE ( [Total Orders], SAMEPERIODLASTYEAR ( dim_date[date] ) )
```

Các hàm này cần cột ngày của bảng Date đã mark, đừng truyền cột ngày trong bảng fact.

![Dòng Total ghi 109,0% vì so hai năm với một năm](/pbi/ly-blank.webp)

Khi đọc kết quả, bạn để ý dòng Total. Dữ liệu bắt đầu từ 2024 nên năm này không có cùng kỳ để so. Dòng Total vì thế lấy doanh thu của hai năm so với riêng năm 2024 và ra 109,0%, một con số không có ý nghĩa. Mức tăng trưởng thật nằm ở dòng 2025, là 9,0%.

Công thức tăng trưởng nên viết là `DIVIDE ( [Total Orders] - [Orders LY], [Orders LY] )`. Cách viết `DIVIDE ( [Total Orders], [Orders LY] ) - 1` cho cùng kết quả khi có số năm trước. Khi không có, `DIVIDE` trả về ô trống, trừ 1 thành -1, và năm đầu tiên hiện mức tăng trưởng -100% dù doanh nghiệp không hề mất đơn nào.

## Viết DAX cho dễ đọc

Khi nhắc tới cột, bạn ghi đủ tên bảng như `fact_orders[status]`. Với measure thì chỉ ghi `[Revenue]`, người đọc nhờ vậy phân biệt được hai loại. Đặt tên measure theo ngôn ngữ của người dùng, xuống dòng theo từng đối số, và luôn thử với một con số đã biết trước khi đưa lên báo cáo.

> [!TRY]
>
> Team muốn biết đơn hoàn tất chiếm bao nhiêu phần trong tổng số đơn. Bạn viết một measure sao cho đúng với từng kênh và đúng cả ở dòng tổng.

> [!ANSWER]
>
> ```dax
> Completed Share =
> DIVIDE (
>     CALCULATE ( [Total Orders], fact_orders[status] = "Completed" ),
>     [Total Orders]
> )
> ```
>
> Cả tử số lẫn mẫu số đều giữ bộ lọc của kênh, riêng tử số có thêm điều kiện về status. Ở dòng tổng, cả hai được tính lại trên mọi kênh. Bạn định dạng kết quả thành phần trăm, không cần nhân 100.

## Tóm lại

Mỗi ô của visual có bộ lọc riêng, kể cả dòng tổng. `CALCULATE` thêm hoặc thay bộ lọc, `ALL` gỡ bộ lọc đi. Tỷ lệ luôn được tính bằng tổng chia tổng, và các phép so sánh theo thời gian cần một bảng Date đầy đủ.
