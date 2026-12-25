# Kiểm soát phạm vi slicer bằng ALL

> Khóa: **Power BI Fundamentals** · Chủ đề: **Thiết kế báo cáo & tương tác** · Độ khó: **trung bình** · Dạng bài: **DAX**

## Bối cảnh

Trang báo cáo của category manager ngành Fashion có hai slicer: năm = 2025 và category = Fashion. Trang còn phải cho biết Fashion chiếm bao nhiêu trong mọi category ở từng tháng, nên cần một measure bỏ qua slicer category.

![Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.](/pbi/visual-128.webp)

## Yêu cầu

- `Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn. Measure này theo cả hai slicer.
- `All Categories`: `Total Revenue` bỏ qua slicer category, vẫn giữ năm và tháng.
- `Category Share`: `Total Revenue` chia cho `All Categories`.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_date[month]` |
| Giá trị (measure cần định nghĩa) | `Total Revenue`, `All Categories`, `Category Share` |
| Slicer / bộ lọc | `dim_date[year]` = 2025, `dim_product[category]` = Fashion |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

