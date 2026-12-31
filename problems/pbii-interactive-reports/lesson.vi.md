# Báo cáo tương tác

Báo cáo bán hàng của UrbanCart có 14 trang. Trang 3 là doanh thu theo tháng, trang 4 là số đơn theo tháng, trang 5 là giá trị đơn trung bình theo tháng, vẫn biểu đồ đó. Các quản lý chỉ mở trang đầu, còn mỗi lần sửa màu, người làm báo cáo phải sửa 14 lần.

Tương tác tốt không phải là gắn thêm nút bấm. Nó giúp người xem tự trả lời câu hỏi tiếp theo mà không phải nhắn cho bạn. Phần lớn thao tác trong bài này làm bằng chuột trong Power BI Desktop, vài chỗ cần thêm một measure ngắn.

## 1. Một biểu đồ, nhiều chỉ số

**Field parameter** cho người xem chọn chỉ số bằng slicer:

1. Vào **Modeling > New parameter > Fields**.
2. Kéo các measure `Revenue`, `Orders`, `Average Order Value` vào danh sách, đặt tên rồi bấm **Create**. Power BI tạo một bảng nhỏ và một slicer.
3. Kéo trường vừa tạo vào trục Y của biểu đồ.

Ba trang giờ còn một. Bạn cũng có thể đưa các **cột** vào parameter, ví dụ region, category, channel_name, rồi đặt nó lên trục X. Người xem sẽ tự chọn cách chia nhỏ số liệu.

Trước khi có tính năng này, người ta dùng một bảng rời, không nối với model, cùng một measure đọc lựa chọn. Bạn sẽ còn gặp cách này trong nhiều báo cáo cũ, và nó hữu ích khi mỗi lựa chọn cần logic riêng:

```dax
Selected Metric =
SWITCH (
    SELECTEDVALUE ( metric_list[metric_name], "Revenue" ),
    "Revenue", [Revenue],
    "Orders", [Orders],
    "Average Order Value", [Average Order Value]
)
```

![Lựa chọn trên slicer đi tới biểu đồ thế nào](/lessons/pbii-interactive-reports/selected-metric.vi.svg)

Đối số thứ hai của `SELECTEDVALUE` là giá trị mặc định. Thiếu nó, biểu đồ sẽ trống khi người xem chưa chọn gì.

## 2. What-if: "Nếu tăng giá 5% thì sao?"

Vào **Modeling > New parameter > Numeric range**, nhập giá trị nhỏ nhất, lớn nhất và bước nhảy. Power BI tạo bảng số, measure đọc giá trị đang chọn và một thanh trượt. Phần còn lại là một measure kịch bản:

```dax
Revenue Scenario =
[Revenue]
    * ( 1 + [Price Change Value] )
    * ( 1 - [Volume Loss Value] )
```

Doanh thu năm 2025 là 1.527,8 triệu. Tăng giá 5% và mất 3% số lượng bán thì được 1.527,8 × 1,05 × 0,97 = 1.556,1 triệu, tức tăng 1,85%.

Hãy để người xem chỉnh cả hai con số. Một kịch bản chỉ có tăng giá mà không nói gì đến lượng bán sẽ lúc nào cũng đẹp, và gây hiểu nhầm. Ghi rõ giả định ngay cạnh thanh trượt.

## 3. Tỷ trọng theo phần đang chọn

Người xem chọn ba ngành trên slicer. Tỷ trọng nên tính trên ba ngành đó hay trên cả công ty?

| category | Revenue | Chia cho `ALL` | Chia cho `ALLSELECTED` |
|---|---|---|---|
| Beauty | 231.135.000 | 15,1% | 22,0% |
| Electronics | 566.700.500 | 37,1% | 54,1% |
| Fashion | 250.445.850 | 16,4% | 23,9% |
| Total | 1.048.281.350 | 68,6% | 100,0% |

`ALL` gỡ mọi bộ lọc trên cột, kể cả slicer. `ALLSELECTED` chỉ gỡ bộ lọc của dòng, còn slicer vẫn giữ. Không có cách nào luôn đúng. Cái sai là để người xem tự đoán, nên hãy ghi vào tên cột: "% toàn công ty" hoặc "% phần đang chọn".

## 4. Tiêu đề và màu sắc tự thay đổi

"Doanh thu theo vùng" là nhãn, không phải thông tin. Tiêu đề nên nói luôn kết quả, và tự đổi khi người xem lọc:

```dax
Headline =
VAR Region = SELECTEDVALUE ( dim_customer[region], "All regions" )
RETURN
    Region & ": " & FORMAT ( [Achievement %], "0.0%" ) & " of target"
```

Chọn biểu đồ, vào **Format > General > Title**, bấm nút **fx** cạnh ô Text rồi chọn measure này. Màu nền và màu chữ cũng có nút fx như vậy. Với màu, hãy viết một measure trả về mã màu, ví dụ `"#2E9D63"`.

> [!WARNING] FORMAT biến số thành text
>
> Kết quả của `FORMAT` là chữ, nên không cộng được và sắp xếp theo bảng chữ cái: "9,0%" đứng sau "10,0%". Chỉ dùng nó cho tiêu đề và câu chữ. Với các cột trong bảng, hãy đặt định dạng ở **Measure tools**.

Cũng đừng chỉ dựa vào màu. Khoảng một trên mười hai nam giới khó phân biệt đỏ và xanh lá, nên luôn hiện kèm con số hoặc biểu tượng.

## 5. Đi sâu vào chi tiết: chọn công cụ nào?

| Người xem muốn… | Dùng | Cách bật |
|---|---|---|
| bấm phải vào một vùng, xem các đơn của vùng đó | **Drillthrough** | Trên trang đích, kéo `region` vào ô Drill through |
| rê chuột là thấy thêm biểu đồ nhỏ | **Tooltip page** | Page information > Allow use as tooltip |
| chuyển giữa biểu đồ và bảng, hoặc xóa hết bộ lọc | **Bookmark** gắn vào nút | View > Bookmarks, View > Selection |

Khi tạo bookmark, hãy để ý mục **Data**. Nếu bật, bookmark ghi lại cả bộ lọc tại lúc tạo. Người xem đang lọc vùng North, bấm nút "Xem dạng bảng", và bộ lọc của họ biến mất. Với nút chỉ để ẩn hiện, hãy tắt Data. Với nút "Xóa bộ lọc" thì ngược lại, phải bật.

## 6. Calculation group: viết một lần cho mọi measure

UrbanCart có 12 measure, và mỗi measure cần thêm bản lũy kế, bản năm trước và bản tăng trưởng. Tức là thêm 36 measure gần giống nhau. **Calculation group** gói phần lặp lại vào một chỗ:

```dax
YTD = CALCULATE ( SELECTEDMEASURE (), DATESYTD ( dim_date[date] ) )

LY = CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( dim_date[date] ) )
```

`SELECTEDMEASURE ()` nghĩa là "measure nào đang nằm trong visual thì lấy measure đó". Vào **Model view > Calculation group** để tạo, rồi kéo cột của nhóm lên cột của matrix. Sau khi tạo, model không cho kéo thẳng cột số vào visual để tự cộng nữa, nên hãy chắc rằng bạn đã có measure cho mọi con số cần dùng.

Với năm, sáu measure thì chưa cần đến nó. Hãy nghĩ tới calculation group khi bạn bắt đầu copy và dán công thức.

> [!TRY]
>
> Người xem chọn cả North và South trên slicer. Tiêu đề hiện ": 97,1% of target", phần tên vùng bị trống. Bạn sửa thế nào để tiêu đề ghi "North, South: 97,1% of target"?
>
> ```dax
> Headline =
> SELECTEDVALUE ( dim_customer[region] ) & ": "
>     & FORMAT ( [Achievement %], "0.0%" ) & " of target"
> ```

> [!ANSWER]
>
> `SELECTEDVALUE` chỉ trả về giá trị khi có **đúng một** vùng. Khi có hai vùng, nó trả về ô trống. `CONCATENATEX` nối tên của mọi vùng đang được chọn:
>
> ```dax
> Headline =
> CONCATENATEX (
>     VALUES ( dim_customer[region] ),
>     dim_customer[region],
>     ", "
> ) & ": " & FORMAT ( [Achievement %], "0.0%" ) & " of target"
> ```
>
> Nếu danh sách có thể dài, hãy kiểm tra số vùng bằng `COUNTROWS` trước và ghi "4 regions" thay cho bốn cái tên.

## Tóm lại

Bắt đầu từ câu hỏi tiếp theo của người xem rồi mới chọn công cụ: parameter để đổi chỉ số, drillthrough để xem chi tiết, bookmark để đổi cách trình bày. Luôn có giá trị mặc định khi chưa chọn gì, và luôn ghi rõ con số phần trăm tính trên cái gì.
