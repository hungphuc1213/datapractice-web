# Data Modeling cơ bản

Sau Power Query, dữ liệu đã sạch nhưng vẫn nằm ở nhiều bảng rời. **Data modeling** là bước nối các bảng lại để một bộ lọc ở bảng này (ví dụ vùng của khách hàng) đi được tới số liệu ở bảng kia (doanh số của đơn hàng). Mô hình tốt giúp DAX đơn giản, report chạy nhanh và số liệu đúng. Từ chủ đề này, các bài dùng star schema UrbanCart đã làm sạch (xem ở tab Data của mỗi bài).

## Bài 9. Bảng fact và bảng dimension

| | **Fact** | **Dimension** |
|---|---|---|
| Chứa | Sự kiện / giao dịch, có số đo để cộng, đếm | Thông tin mô tả: ai, cái gì, ở đâu, khi nào |
| Số dòng | Nhiều, tăng mỗi ngày | Ít, ít thay đổi |
| Ví dụ UrbanCart | `fact_orders`: mỗi dòng là một đơn | `dim_customer`, `dim_product`, `dim_channel`, `dim_date` |
| Cột điển hình | Khóa ngoại (`customer_id`...), số đo (`quantity`, `sales_amount`) | Khóa chính (`customer_id`), thuộc tính (`city`, `region`, `segment`) |

**Star schema** đặt bảng fact ở giữa, các bảng dimension xung quanh, mỗi dimension nối với fact bằng một relationship. Đây là mô hình Power BI được tối ưu cho.

```
            dim_date
               |
dim_customer — fact_orders — dim_product
               |
           dim_channel
```

Vì sao không gộp tất cả vào một bảng lớn? Một bảng phẳng lặp lại thông tin khách hàng và sản phẩm trên mọi đơn, file nặng hơn, khó cập nhật (đổi tên một category phải sửa hàng nghìn dòng), và các phép đếm khách hàng dễ sai.

> **[Ảnh cần chụp]** Model view của UrbanCart gồm `fact_orders` và 4 bảng dimension, xếp theo hình ngôi sao.

## Bài 10. Relationship

Một relationship nối **một cột của bảng dimension** (mỗi giá trị xuất hiện một lần: phía `1`) với **một cột của bảng fact** (giá trị lặp lại: phía `*`). Power BI thường tự tạo relationship khi hai cột cùng tên; luôn kiểm tra lại trong Model view.

| Thuộc tính | Giá trị nên dùng | Ý nghĩa |
|---|---|---|
| **Cardinality** | One to many (1:\*) | Một khách hàng có nhiều đơn |
| **Cross filter direction** | Single | Bộ lọc chảy từ dimension sang fact, không ngược lại |
| **Active** | Có | Relationship được dùng mặc định |

Tạo relationship: trong Model view, kéo `customer_id` của `dim_customer` thả lên `customer_id` của `fact_orders`; hoặc **Home → Manage relationships → New**.

**Bộ lọc đi theo mũi tên.** Khi bạn đặt `dim_customer[region]` vào một table visual cùng tổng `fact_orders[sales_amount]`, mỗi dòng region lọc bảng `dim_customer`, bộ lọc chảy theo relationship sang `fact_orders`, và phép cộng chỉ tính các đơn của vùng đó.

**Dấu hiệu thiếu relationship:** mọi dòng của visual hiện **cùng một con số** (tổng của cả bảng), vì bộ lọc không đi được tới bảng fact.

> **[Ảnh cần chụp]** Hộp thoại Edit relationship giữa `dim_customer` và `fact_orders`: Cardinality = Many to one, Cross filter direction = Single.

## Bài 11. Bảng Date

Cột `order_date` chỉ có những ngày có đơn hàng. Để phân tích theo năm, quý, tháng và dùng time intelligence (YTD, so với năm trước), Power BI cần một **bảng Date** đủ mọi ngày liên tục.

Tạo bằng DAX (**Modeling → New table**):

```dax
dim_date = CALENDAR ( DATE ( 2024, 1, 1 ), DATE ( 2025, 12, 31 ) )
```

`CALENDAR` trả về một cột `Date` chứa mọi ngày từ ngày đầu tới ngày cuối, **tính cả hai đầu**. Thêm các cột (**Table tools → New column**):

```dax
Year = YEAR ( dim_date[Date] )
Quarter = "Q" & QUARTER ( dim_date[Date] )
Month = MONTH ( dim_date[Date] )
MonthName = FORMAT ( dim_date[Date], "mmm" )
```

Rồi:

1. **Table tools → Mark as date table** → chọn cột `Date`. Power BI kiểm tra cột không trùng, không trống và liên tục.
2. Trong Model view, nối `dim_date[Date]` (phía `1`) với `fact_orders[order_date]` (phía `*`).
3. Từ đây, luôn lọc và nhóm thời gian bằng cột của `dim_date`, không dùng `fact_orders[order_date]`.

Trong các bài tập trên web, `dim_date` đã được tạo sẵn và mark as date table (cột `date`). Ở bài pbi-111, bảng chỉ có cột `date` và bạn tự thêm cột `year`, `quarter` bằng calculated column.

> **[Ảnh cần chụp]** Bảng `dim_date` trong Table view với các cột Year, Quarter, Month, MonthName.

## Bài 12. Hoàn thiện mô hình

- **Sort by column:** cột `MonthName` (Jan, Feb...) mặc định sắp theo bảng chữ cái, nên Apr đứng đầu. Chọn cột `MonthName` → **Column tools → Sort by column → Month**.
- **Ẩn field:** chuột phải vào các cột khóa ở bảng fact (`customer_id`, `product_id`, `channel_id`) → **Hide in report view**. Người xem report chỉ lọc bằng cột của dimension, tránh nhầm lẫn.
- **Format số:** chọn cột `sales_amount` → **Column tools → Format** → Whole number, bật dấu phân cách hàng nghìn.
- **Đặt tên rõ ràng:** bảng `fact_` / `dim_`, measure viết tên dễ đọc (`Total Revenue`), không viết tắt khó hiểu.

> **[Ảnh cần chụp]** Model view hoàn chỉnh: các cột khóa của `fact_orders` đã ẩn (biểu tượng con mắt gạch chéo).
