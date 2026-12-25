# Dimensional modeling

Giám đốc vùng mở báo cáo và thấy Central, North, South đều đạt đúng 3.235.677.000 đồng. Công thức `SUM` không sai. Cột `region` được lấy từ một bảng chưa nối với bảng đơn hàng, nên bộ lọc theo vùng không có đường nào để đi tới các đơn.

![Mọi vùng cùng một doanh thu: dấu hiệu điển hình của lỗi model](/pbi/same-total.webp)

Dimensional modeling là cách tổ chức các bảng để bộ lọc luôn đi đúng đường. Học xong bài này, bạn sẽ tự thiết kế được một star schema, hiểu từng relationship có nhiệm vụ gì, và chẩn đoán được model chỉ từ những gì báo cáo hiển thị.

## Bắt đầu từ grain

**Grain** là ý nghĩa của một dòng trong bảng fact. Với UrbanCart, một dòng của `fact_orders` là một đơn hàng của một sản phẩm.

![fact_orders: mỗi dòng là một đơn](/pbi/table-fact.webp)

Grain quyết định bạn đếm và cộng thế nào cho đúng. Giả sử Mai mua một áo, một mũ và một túi trong cùng một đơn. Tùy cách thiết kế, lần mua này nằm trên một dòng hoặc ba dòng:

| Grain | Số dòng | `COUNTROWS` | Cách đếm đơn đúng |
|---|---|---|---|
| Một dòng = một đơn | 1 | 1 | 1 |
| Một dòng = một sản phẩm trong đơn | 3 | 3 | `DISTINCTCOUNT(order_id)` = 1 |

Cùng công thức `COUNTROWS` mà đúng ở bảng thứ nhất và sai ở bảng thứ hai. Vì vậy trước khi làm gì khác, bạn hãy viết grain thành một câu, và đừng để hai grain lẫn trong cùng một bảng.

## Fact và dimension

| | Fact | Dimension |
|---|---|---|
| Vai trò | Ghi nhận sự kiện nghiệp vụ | Mô tả ngữ cảnh: ai, cái gì, ở đâu, khi nào |
| Nội dung | Khóa ngoại và số đo | Khóa chính và thuộc tính |
| Hình dạng | Dài, ít cột, tăng liên tục | Ngắn, nhiều cột, thay đổi chậm |
| Dùng để | Tính toán | Lọc và nhóm |
| UrbanCart | `fact_orders` | `dim_customer`, `dim_product`, `dim_channel`, `dim_date` |

## Star schema

![Star schema của UrbanCart](/pbi/model.webp)

Trong star schema, bảng fact nằm ở giữa và mỗi dimension cách fact đúng một relationship. So với việc dồn tất cả vào một bảng phẳng, cách này nén tốt hơn vì các thuộc tính lặp lại nằm ở bảng nhỏ, kết quả lọc dễ đoán hơn và công thức DAX ngắn hơn. Bạn còn dùng lại được dimension: cùng một `dim_date` phục vụ cả bảng đơn hàng lẫn bảng mục tiêu sau này.

Nếu tách tiếp `dim_product` thành bảng category và bảng brand, bạn có **snowflake schema**. Trong Power BI, thường nên gộp lại cho đơn giản.

## Relationship và hướng lọc

![Relationship một-nhiều từ dim_customer sang fact_orders](/pbi/relationship.webp)

Hai ký hiệu ở hai đầu đường nối cho biết **cardinality** của relationship. Phía `1` nằm ở dimension, nơi khóa phải duy nhất và không trống. Phía `*` (nhiều) nằm ở fact, nơi khóa được phép lặp. Mũi tên cho biết bộ lọc truyền theo hướng nào.

Hãy đi theo một lần lọc. Người đọc chọn `South` ở cột `dim_customer[region]`, và trong bảng khách hàng còn lại hai người là C02 và C05. Bộ lọc theo relationship sang `fact_orders`, chỉ giữ các đơn của hai khách này, rồi `SUM ( fact_orders[sales_amount] )` cộng những đơn còn lại. Khi thiếu relationship, bộ lọc dừng ngay ở bảng khách hàng, nên vùng nào cũng hiện tổng của cả công ty như ở đầu bài.

Bạn nên giữ cross-filter direction ở chế độ *Single*. Chế độ *Both* có thể tạo ra nhiều đường lọc chồng chéo và làm model chậm. Còn khi Power BI đề xuất relationship nhiều-nhiều (many-to-many), nguyên nhân thường là khóa ở dimension bị lặp hoặc model đang thiếu một dimension.

## Bảng Date riêng

`dim_date` có 731 dòng, mỗi ngày của hai năm 2024-2025 một dòng, kể cả những ngày không có đơn.

![dim_date: mỗi ngày một dòng](/pbi/table-date.webp)

Để các hàm so sánh theo thời gian tính đúng, bảng này phải phủ trọn năm và không thiếu ngày nào. Bạn dùng *Mark as date table* trên cột `date`, rồi tắt *Auto date/time* để Power BI không tạo thêm bảng ngày ẩn cho từng cột ngày.

Bảng Date thường có thêm các cột để nhóm như năm, quý, tháng. Bạn tạo chúng bằng calculated column, công thức được tính một lần cho từng dòng:

```dax
dim_date[month] = MONTH ( dim_date[date] )
dim_date[month_name] = FORMAT ( dim_date[date], "mmm" )
dim_date[month_label] = "Tháng " & MONTH ( dim_date[date] )
```

`YEAR` và `QUARTER` dùng tương tự, và dấu `&` nối hai đoạn text với nhau.

Một lỗi hay gặp là tháng bị xếp theo bảng chữ cái, làm biểu đồ mất hẳn xu hướng:

![Tháng bị xếp theo alphabet](/pbi/months.webp)

Để sửa, bạn chọn cột `month_name`, bấm *Sort by column* và chọn cột `month`.

## Giữ lại nhóm Unknown

Khách không khai báo thành phố được gán vào vùng `Unknown`, với doanh thu 72.271.400 đồng, khoảng 2,2% tổng doanh thu.

![Doanh thu theo vùng, có dòng Unknown](/pbi/visual-110.webp)

Đừng ẩn dòng này đi. Có nó thì tổng luôn khớp, và đội dữ liệu cũng biết còn bao nhiêu hồ sơ cần bổ sung.

## Checklist duyệt model

- Grain của từng bảng fact được viết thành một câu.
- Khóa ở dimension duy nhất, không trống.
- Mọi relationship là một-nhiều, lọc một chiều.
- Không còn bảng nào đứng một mình ngoài ý muốn.
- Khóa kỹ thuật ở bảng fact đã được ẩn khỏi Report view.
- Có một bảng Date đã mark.

> [!TRY]
>
> Với mỗi hiện tượng sau, bạn kiểm tra gì đầu tiên?
>
> 1. Category nào cũng có cùng một doanh thu.
> 2. Trên trục, tháng Tư (April) đứng trước tháng Một (January).
> 3. Biểu đồ theo vùng có một dòng tên *(Blank)*.

> [!ANSWER]
>
> 1. Relationship giữa `dim_product` và `fact_orders`, có thể đang thiếu hoặc không active.
> 2. Cột `month_name` đang được xếp như text. Dùng *Sort by column* với cột `month`.
> 3. Bảng fact có `customer_id` không tồn tại trong `dim_customer`. Bạn bổ sung khách đó hoặc thêm một dòng Unknown.

## Tóm lại

Khi mọi dòng của báo cáo hiện cùng một số, hãy kiểm tra relationship trước khi sửa DAX. Dùng dimension để lọc và nhóm, dùng fact để tính toán. Star schema với relationship một-nhiều, lọc một chiều là lựa chọn nên giữ trong hầu hết dự án.
