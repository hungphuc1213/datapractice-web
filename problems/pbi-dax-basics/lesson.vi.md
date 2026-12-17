# DAX cơ bản

**DAX** (Data Analysis Expressions) là ngôn ngữ công thức của Power BI. Nhìn qua thì giống công thức Excel (`SUM`, `IF`, `DIVIDE`), nhưng DAX làm việc trên **cột và bảng**, không phải trên ô. Chủ đề này đi từ measure đầu tiên tới `CALCULATE`, `ALL` và time intelligence, đủ để dựng mọi KPI của một dashboard bán hàng. Các bài dùng star schema UrbanCart với bảng `dim_date` (cột `date`, `year`, `quarter`, `month`, `month_name`), xem ở tab Data.

## Bài 13. Calculated column và measure

| | **Calculated column** | **Measure** |
|---|---|---|
| Tính khi nào | Một lần cho **từng dòng**, lúc refresh | Mỗi lần visual cần, cho **từng ô** của visual |
| Lưu ở đâu | Lưu trong bảng, tốn dung lượng | Không lưu, chỉ là công thức |
| Ngữ cảnh | **Row context**: thấy giá trị của dòng hiện tại | **Filter context**: thấy các bộ lọc của ô (năm, vùng, slicer...) |
| Dùng để | Tạo thuộc tính để lọc / nhóm (phân loại đơn, nhóm tuổi) | Tính số liệu tổng hợp (doanh thu, tỷ lệ, tăng trưởng) |

Calculated column (**Table tools → New column**):

```dax
gross_amount = fact_orders[quantity] * fact_orders[unit_price]
```

Measure (**Home → New measure**):

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )
```

Quy tắc chung: **cần lọc / nhóm theo nó → column; cần tính con số → measure.** Phần lớn công thức trong report là measure.

Tham chiếu cột luôn viết đủ tên bảng `fact_orders[quantity]`; tham chiếu measure chỉ viết tên trong ngoặc vuông `[Total Revenue]`. Nên tạo một bảng trống tên `_Measures` (Home → Enter data) để chứa mọi measure cho gọn.

> **[Ảnh cần chụp]** Thanh công thức khi tạo measure `Total Revenue`, và pane Data với biểu tượng measure.

## Bài 14. Các hàm tổng hợp

| Hàm | Ý nghĩa | Ví dụ UrbanCart |
|---|---|---|
| `SUM ( cột )` | Tổng | `Total Revenue = SUM ( fact_orders[sales_amount] )` |
| `COUNTROWS ( bảng )` | Đếm số dòng | `Total Orders = COUNTROWS ( fact_orders )` |
| `DISTINCTCOUNT ( cột )` | Đếm giá trị khác nhau | `Customers = DISTINCTCOUNT ( fact_orders[customer_id] )` |
| `AVERAGE ( cột )` | Trung bình | `Avg Quantity = AVERAGE ( fact_orders[quantity] )` |
| `MIN` / `MAX` | Nhỏ nhất / lớn nhất | `Last Order Date = MAX ( fact_orders[order_date] )` |

Một measure cho kết quả khác nhau ở mỗi ô vì mỗi ô có filter context riêng: ở dòng `2025` của một table visual, `[Total Revenue]` chỉ cộng các đơn năm 2025.

**Trong Power BI Desktop**, card mặc định hiển thị gọn (12,35bn, 5,85K); muốn đọc đủ con số thì chọn card → Format → Callout value → **Display units = None**.

## Bài 15. DIVIDE, IF và SWITCH

Luôn dùng `DIVIDE` thay vì dấu `/`: khi mẫu số bằng 0 (một tháng không có đơn), `DIVIDE` trả về BLANK thay vì lỗi.

```dax
AOV = DIVIDE ( [Total Revenue], [Total Orders] )
Total Cost = SUM ( fact_orders[cost_amount] )
Margin % = DIVIDE ( [Total Revenue] - [Total Cost], [Total Revenue] )
```

Chú ý: **tỷ lệ của các tổng**, không phải trung bình các tỷ lệ. `Margin %` lấy tổng lãi chia tổng doanh thu, nên đơn lớn có trọng số lớn hơn đơn nhỏ.

`IF` cho hai nhánh, `SWITCH ( TRUE (), ... )` cho nhiều nhánh và dễ đọc hơn `IF` lồng nhau:

```dax
order_size =
SWITCH (
    TRUE (),
    fact_orders[sales_amount] >= 5000000, "Large",
    fact_orders[sales_amount] >= 1000000, "Medium",
    "Small"
)
```

`SWITCH ( TRUE (), ... )` trả về kết quả của **điều kiện đúng đầu tiên**, nên xét ngưỡng cao trước. Cột `order_size` là calculated column (cần dùng để nhóm), không phải measure.

Định dạng phần trăm: chọn measure → **Measure tools → Format → Percentage**, 2 chữ số thập phân.

## Bài 16. CALCULATE cơ bản

`CALCULATE` là hàm quan trọng nhất của DAX: nó **tính một biểu thức trong filter context đã được sửa**.

```dax
Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )
```

Đọc là: "tính `[Total Revenue]`, nhưng thêm bộ lọc `status = Completed`". Bộ lọc này cộng dồn với các bộ lọc đang có của ô (năm, vùng, slicer). Từ bài này, **`[Revenue]` (đơn Completed) là KPI doanh thu chính của khóa**, vì đơn hủy và đơn trả hàng không mang lại tiền.

Có thể đặt nhiều bộ lọc, kể cả trên cột của bảng dimension:

```dax
App Revenue =
CALCULATE ( [Revenue], dim_channel[channel_name] = "App" )

Cancelled Orders =
CALCULATE ( [Total Orders], fact_orders[status] = "Cancelled" )

Cancellation Rate = DIVIDE ( [Cancelled Orders], [Total Orders] )
```

Ở `Cancellation Rate`, mẫu số `[Total Orders]` không có bộ lọc status, nên là **mọi** đơn: đúng định nghĩa tỷ lệ hủy.

> **[Ảnh cần chụp]** Table visual theo `dim_channel[channel_name]` với ba cột `Total Revenue`, `Revenue`, `Cancellation Rate`.

## Bài 17. % of total với ALL

`ALL` **gỡ bộ lọc** khỏi một bảng hoặc một cột. Dùng trong `CALCULATE` để tính mẫu số "tổng của tất cả":

```dax
Revenue % of Total =
DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_product ) ) )
```

Ở dòng Electronics, tử số bị lọc theo Electronics, mẫu số đã gỡ mọi bộ lọc về sản phẩm nên là doanh thu của mọi category. Các bộ lọc khác (năm của slicer, status bên trong `[Revenue]`) **vẫn giữ nguyên**.

`ALL` trên một **cột** chỉ gỡ bộ lọc của cột đó:

```dax
Region % =
DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[region] ) ) )
```

Khi lọc năm 2025, mẫu số vẫn là doanh thu 2025. Nếu viết `ALL ( fact_orders )`, bạn gỡ luôn bộ lọc năm (vì bộ lọc năm đi tới `fact_orders` qua relationship), mẫu số thành doanh thu cả hai năm.

**Kiểm tra nhanh:** các dòng của một measure tỷ trọng cộng lại phải bằng 100%. Nếu mọi dòng đều 100%, bạn quên `ALL`.

## Bài 18. Time intelligence nhập môn

Time intelligence cần bảng Date đã **mark as date table** và nối với bảng fact (bài 11). Luôn truyền cột `dim_date[Date]`, không dùng `fact_orders[order_date]`.

```dax
Revenue YTD = TOTALYTD ( [Revenue], dim_date[Date] )

Revenue LY =
CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[Date] ) )

Revenue YoY % = DIVIDE ( [Revenue] - [Revenue LY], [Revenue LY] )
```

| Measure | Ở dòng tháng 6/2025 |
|---|---|
| `[Revenue]` | Doanh thu tháng 6/2025 |
| `[Revenue YTD]` | Cộng dồn 1/1/2025 → 30/6/2025 |
| `[Revenue LY]` | Doanh thu tháng 6/2024 |
| `[Revenue YoY %]` | (tháng 6/2025 − tháng 6/2024) / tháng 6/2024 |

Ở cấp năm, `SAMEPERIODLASTYEAR` lùi cả năm 2025 về 2024, nên `[Revenue YoY %]` ở dòng 2025 là tăng trưởng cả năm. Các dòng năm 2024 để trống vì bảng Date bắt đầu từ 2024.

> **[Ảnh cần chụp]** Matrix theo Year → Month với bốn measure ở bảng trên.

## Làm bài DAX trên web

1. Đọc mục **Visual được chấm** của đề: hàng (Rows), slicer và các measure cần định nghĩa (Values).
2. Viết mỗi định nghĩa thành một khối bắt đầu ở đầu dòng: `Tên measure = công thức`, hoặc `bảng[cột] = công thức` cho calculated column. Công thức dài có thể xuống dòng, thụt lề các dòng sau.
3. Đặt **đúng tên** các measure ở mục Values; bạn có thể thêm measure phụ (ví dụ `Total Revenue` để `Revenue` dùng lại).
4. **Chạy thử** hiện visual của bạn trên Test 1. **Nộp bài** chấm thêm trên bộ dữ liệu ẩn.
5. Measure trả về số thô: tỷ lệ là phân số (`0.28` cho 28%), không cần định dạng.

Comment viết sau `--` hoặc `//`. Tên bảng và tên cột không phân biệt hoa / thường (`dim_date[Date]` = `dim_date[date]`).
