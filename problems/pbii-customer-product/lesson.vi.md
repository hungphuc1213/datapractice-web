# Phân tích khách hàng và sản phẩm

Năm 2025, UrbanCart bán được 1.527,8 triệu. Đội mua hàng hỏi: "Nên đàm phán giá với nhà cung cấp nào trước?" Đội marketing hỏi: "Bao nhiêu khách là khách mới?" Tổng doanh thu không trả lời được câu nào trong hai câu đó.

Cả hai đều cần so sánh **từng sản phẩm hoặc từng khách với những sản phẩm, khách còn lại**. Bài này đi qua bốn cách so sánh hay dùng: xếp hạng, lấy top N, cộng dồn và đối chiếu danh sách.

## 1. RANKX: đứng thứ mấy, trong nhóm nào?

`RANKX` nhận một bảng và một phép tính. Nó tính giá trị cho mọi dòng của bảng rồi xem dòng hiện tại đứng ở đâu.

```dax
Category Rank =
RANKX ( ALL ( dim_product[category] ), [Revenue] )
```

Phần dễ sai là cái bảng. Đặt ngành hàng lên dòng của visual thì mỗi dòng chỉ thấy đúng một ngành. Nếu viết `VALUES` thay cho `ALL`, ngành đó thi một mình và luôn về nhất.

| category | Revenue | Dùng `VALUES` | Dùng `ALL` |
|---|---|---|---|
| Electronics | 566.700.500 | 1 | 1 |
| Home & Kitchen | 267.636.000 | 1 | 2 |
| Fashion | 250.445.850 | 1 | 3 |
| Beauty | 231.135.000 | 1 | 4 |
| Sports | 211.876.500 | 1 | 5 |

`ALLSELECTED` nằm ở giữa: nó xếp hạng trong số những ngành người xem đang chọn trên slicer. Trước khi viết, hãy hỏi "thứ hạng trong nhóm nào?".

Khi có hai dòng bằng nhau, mặc định chúng cùng hạng 2 và dòng sau nhảy xuống hạng 4. Thêm `DENSE` ở đối số cuối nếu bạn muốn dòng sau là hạng 3.

## 2. TOPN: một bảng nhỏ dùng làm bộ lọc

`TOPN` không trả về con số. Nó trả về một **bảng** gồm N dòng đầu, và bạn đưa bảng đó vào `CALCULATE`:

```dax
Top 5 Revenue =
CALCULATE (
    [Revenue],
    TOPN ( 5, ALL ( dim_product[product_name] ), [Revenue], DESC )
)
```

Năm sản phẩm bán chạy nhất trong số 60 sản phẩm mang về 387,8 triệu, tức 25,4% doanh thu năm 2025. Đặt measure này theo vùng thì mỗi vùng có **top 5 của riêng mình**, vì `TOPN` xếp hạng bên trong bộ lọc của dòng. Muốn mọi vùng dùng chung một top 5 thì phải gỡ bộ lọc vùng trong lúc xếp hạng.

> [!WARNING] TOPN có thể trả về nhiều hơn N dòng
>
> Khi vị trí cuối có hai sản phẩm bằng nhau, `TOPN` giữ cả hai. Với doanh thu thì hiếm gặp, nhưng với số đơn thì rất thường xuyên. Nếu chỉ cần ẩn bớt dòng trên một visual, bộ lọc **Top N** trong Filters pane là đủ, không phải viết DAX.

## 3. Cộng dồn: Pareto và nhóm ABC

Kho muốn biết sản phẩm nào đáng được kiểm đếm thường xuyên. Cách làm quen thuộc là xếp theo doanh thu, cộng dồn từ trên xuống rồi cắt ở mốc 80% và 95%.

![Đường cộng dồn của 60 sản phẩm](/lessons/pbii-customer-product/pareto.vi.svg)

Nhiều người mặc định 20% sản phẩm tạo ra 80% doanh thu. Ở UrbanCart phải cần 35 trên 60 sản phẩm, tức 58%. Con số 80/20 là một gợi ý để đi tìm, không phải quy luật. Hãy tính trên dữ liệu của bạn trước khi nói.

Về DAX, "cộng dồn từ trên xuống" có nghĩa là: lấy mọi dòng bán **bằng hoặc nhiều hơn** dòng hiện tại. Ví dụ với ngành hàng:

```dax
Cumulative % =
VAR ThisRevenue = [Revenue]
VAR Categories =
    ADDCOLUMNS ( ALL ( dim_product[category] ), "@Revenue", [Revenue] )
RETURN
    DIVIDE (
        SUMX ( FILTER ( Categories, [@Revenue] >= ThisRevenue ), [@Revenue] ),
        SUMX ( Categories, [@Revenue] )
    )
```

`ADDCOLUMNS` dựng một bảng tạm gồm năm ngành kèm doanh thu. Đứng ở dòng Fashion, `FILTER` giữ lại Electronics, Home & Kitchen và chính Fashion, nên kết quả là 71,0%. Dấu `@` trong tên cột chỉ là quy ước, để người đọc biết đây là cột tạm.

Khi cần một bảng tạm có nhiều cột lấy từ nhiều bảng, dùng `SUMMARIZE`. Công thức sau đếm số cặp khách và ngành hàng rồi chia cho số khách. Năm 2025, một khách mua trung bình ở 2,3 ngành:

```dax
Categories per Customer =
DIVIDE (
    COUNTROWS (
        SUMMARIZE ( fact_orders, fact_orders[customer_id], dim_product[category] )
    ),
    DISTINCTCOUNT ( fact_orders[customer_id] )
)
```

## 4. Khách mới, khách ở lại, khách rời đi

Năm 2024 có 400 khách mua hàng, năm 2025 có 443. Nhìn qua thì có vẻ thêm được 43 khách. Đặt hai danh sách cạnh nhau, câu chuyện khác hẳn:

![Danh sách khách của hai năm](/lessons/pbii-customer-product/kept-lost.vi.svg)

UrbanCart có thêm 102 khách và mất 59 khách. Đây là hai việc khác nhau, thường do hai đội khác nhau xử lý.

DAX so sánh danh sách bằng hai hàm:

- `INTERSECT ( A, B )` giữ những ai có trong cả A và B.
- `EXCEPT ( A, B )` giữ những ai có trong A nhưng không có trong B. Đổi chỗ A và B thì ra câu trả lời khác.

Danh sách năm trước lấy bằng `CALCULATETABLE`, tức là `CALCULATE` nhưng trả về bảng. Nhớ lọc đơn Completed ở **cả hai** danh sách, nếu không thì khách đặt rồi hủy cũng được tính là "đã mua".

"Khách mới" cần định nghĩa rõ hơn một chút. Tháng 3/2025 có 95 khách mua hàng. Nếu chỉ so với tháng 2 thì có 74 người "mới", nhưng phần lớn là khách quen nghỉ mua một tháng. Xét toàn bộ lịch sử trước đó, chỉ 13 người thật sự mua lần đầu.

> [!WARNING] Đừng tính khách rời đi khi kỳ chưa kết thúc
>
> Dữ liệu dừng ở tháng 6/2026. So danh sách năm 2026 với cả năm 2025, hàng trăm khách sẽ bị gọi là "đã rời đi" dù họ chỉ chưa mua trong nửa đầu năm.

## 5. Chia khách thành nhóm

Khi muốn đặt nhóm khách lên trục của biểu đồ hoặc vào slicer, bạn cần một **calculated column**, vì measure không đặt được ở đó. Cách chia quen thuộc nhất là RFM: mua gần đây không (Recency), mua bao nhiêu lần (Frequency), chi bao nhiêu (Monetary).

Dùng hai yếu tố đầu, tính đến ngày 30/6/2026, ta có:

| Nhóm | Điều kiện | Số khách | Doanh thu |
|---|---|---|---|
| Loyal | từ 5 đơn, đơn cuối trong 120 ngày | 144 | 1.374.927.100 |
| At risk | từ 5 đơn, đơn cuối đã lâu hơn | 151 | 1.580.884.150 |
| Occasional | dưới 5 đơn | 253 | 593.454.900 |
| No order | chưa mua lần nào | 52 | |

Nhóm At risk mang về nhiều tiền nhất từ trước đến nay, và đang im lặng. Đó là danh sách nên gọi trước.

Một cách chia khác là theo **cohort**, tức quý mà khách mua lần đầu. So các cohort với nhau sẽ biết khách đến sau có quay lại nhiều như khách đến trước không. Chỉ cần nhớ cho mọi cohort cùng một khoảng thời gian, chẳng hạn 90 ngày kể từ đơn đầu.

Calculated column chỉ tính lại khi refresh và không đổi theo slicer. Nếu người dùng cần đổi mốc 120 ngày ngay trên báo cáo, hãy viết measure.

> [!TRY]
>
> Đồng nghiệp viết công thức dưới đây để đếm khách mới của từng tháng. Con số nào cũng cao bất thường. Vì sao?
>
> ```dax
> New Customers =
> COUNTROWS (
>     EXCEPT (
>         VALUES ( fact_orders[customer_id] ),
>         CALCULATETABLE (
>             VALUES ( fact_orders[customer_id] ),
>             PREVIOUSMONTH ( dim_date[date] )
>         )
>     )
> )
> ```

> [!ANSWER]
>
> Công thức chỉ loại những người có mua ở **tháng liền trước**. Khách mua tháng 1, nghỉ tháng 2 rồi quay lại tháng 3 vẫn bị tính là khách mới.
>
> Danh sách thứ hai phải gồm mọi người đã mua trước tháng đang xét:
>
> ```dax
> New Customers =
> VAR MonthStart = MIN ( dim_date[date] )
> RETURN
>     COUNTROWS (
>         EXCEPT (
>             VALUES ( fact_orders[customer_id] ),
>             CALCULATETABLE (
>                 VALUES ( fact_orders[customer_id] ),
>                 ALL ( dim_date ),
>                 dim_date[date] < MonthStart
>             )
>         )
>     )
> ```
>
> Công thức này đếm đơn ở mọi trạng thái. Trong bài tập, bạn còn phải giới hạn ở đơn Completed.

## Tóm lại

Xếp hạng, top N và cộng dồn đều bắt đầu từ câu hỏi "so với ai?", và câu trả lời nằm ở `ALL`, `ALLSELECTED` hay `VALUES`. `TOPN` trả về bảng để làm bộ lọc. `INTERSECT` và `EXCEPT` đối chiếu hai danh sách khách. Nhóm nào cần đặt lên trục hay vào slicer thì phải là một cột.
