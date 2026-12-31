# Phần 4: Nên làm gì tiếp theo?

> Khóa: **Intermediate Power BI** · Chủ đề: **Dự án cuối khóa: báo cáo ban giám đốc** · Độ khó: **khó** · Dạng bài: **DAX**

## Bối cảnh

Bảng cuối cùng là bảng ban giám đốc sẽ nhớ. Với mỗi vùng, nó cho biết còn thiếu bao nhiêu, phải kéo lại bao nhiêu phần doanh thu đã mất thì bù đủ, và nên làm gì. Với UrbanCart, kéo lại tối đa 10% doanh thu đã mất là khả thi. Cần nhiều hơn thế thì vùng đó phải tìm thêm khách mới.

## Yêu cầu

- `Revenue`: `sales_amount` của các đơn **Completed**. `Target to Date`: chỉ tiêu của những tháng đã có đơn hàng (tháng 1 đến tháng 6). `fact_target` không có quan hệ với vùng.
- `Gap to Target`: `Target to Date` − `Revenue`, bằng 0 nếu vùng đã vượt chỉ tiêu. Để trống khi không có chỉ tiêu. Dòng **Total** cộng phần thiếu của các vùng: vùng này dư không bù được cho vùng khác.
- `Win-back Needed %`: `Gap to Target` / doanh thu tháng 1–6/2025 của những khách không có `Revenue` trong tháng 1–6/2026. Để trống khi không có chỉ tiêu và ở dòng Total.
- `Recommendation`: không có chỉ tiêu → `Assign a region`; thiếu 0 → `Stay on plan`; cần đến 10% trở xuống → `Win back customers`; hơn 10% → `Win back and find new customers`. Dòng Total để trống.

## Visual được chấm

| Thành phần | Thiết lập |
|---|---|
| Hàng (Rows) | `dim_customer[region]` (có dòng Total) |
| Giá trị (measure cần định nghĩa) | `Gap to Target`, `Win-back Needed %`, `Recommendation` |
| Slicer / bộ lọc | `dim_date[year]` = 2026 |

## Mô hình dữ liệu

Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_target.month_start` → `dim_date.date`

