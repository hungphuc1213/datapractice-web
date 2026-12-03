# Giao dịch lớn nhất và nhỏ nhất theo dòng sản phẩm

> Chủ đề: **Tổng hợp có điều kiện** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **PeakForm**, một chuỗi bán lẻ đồ thể thao (hư cấu) có cửa hàng và web shop ở bốn vùng. Dữ liệu bán hàng của quý nằm ở sheet `sales`; giao dịch bị trả hàng (`returned` = Yes) không được tính vào doanh thu. Bộ phận tài chính kiểm tra độ chênh của quy mô giao dịch theo từng dòng sản phẩm.

## Dữ liệu

**Sheet `sales`** — 30 giao dịch ở dòng 2-31 trên mọi test

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `sale_id` | số (nguyên) | Mã giao dịch |
| B | `sale_date` | ngày | Ngày bán (quý 1/2026) |
| C | `region` | văn bản | North, South, East hoặc West |
| D | `channel` | văn bản | Online hoặc Store |
| E | `product_line` | văn bản | Apparel, Shoes hoặc Gear |
| F | `sku` | văn bản | Mã hàng: tiền tố thương hiệu + số (vd. NOVA-1042) |
| G | `units` | số (nguyên) | Số đơn vị bán |
| H | `revenue` | số (2 chữ số thập phân) | Doanh thu của giao dịch (USD) |
| I | `discount_pct` | số | Mức giảm giá (0.1 = 10%; trống = không giảm) |
| J | `returned` | văn bản | Yes nếu hàng bị trả lại, ngược lại No |

**Sheet `settings`** — một dòng (dòng 2): tham số của báo cáo

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `start_date` | ngày | Ngày đầu của khoảng báo cáo |
| B | `end_date` | ngày | Ngày cuối của khoảng báo cáo (tính cả ngày này) |
| C | `big_sale_min` | số (2 chữ số thập phân) | Doanh thu từ đó một giao dịch được coi là lớn (USD) |
| D | `sku_prefix` | văn bản | Tiền tố thương hiệu cần phân tích (vd. NOVA-) |

## Sheet Answer

Điền công thức vào các ô được tô màu **B2:D4** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột.

## Yêu cầu

- `max_sale` = doanh thu lớn nhất **của dòng sản phẩm** (`MAXIFS`), không phải của cả sheet.
- `min_sale` = doanh thu nhỏ nhất trong các giao dịch **không bị trả** của dòng (`MINIFS` với `returned` = "No").
- `big_sales` đếm giao dịch không bị trả của dòng có `revenue` **>=** `settings!$C$2`.

## Kết quả

Bảng đáp án (vùng A1:D4), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_line` | Dòng sản phẩm (đã điền sẵn) |
| 2 | `max_sale` | Giao dịch không bị trả lớn nhất của dòng |
| 3 | `min_sale` | Giao dịch không bị trả nhỏ nhất của dòng |
| 4 | `big_sales` | Số giao dịch không bị trả của dòng có doanh thu >= big_sale_min |

**Thứ tự dòng:** Mỗi nhãn ở cột A một dòng (đã điền sẵn).

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| product_line | max_sale | min_sale | big_sales |
|---|---|---|---|
| Apparel | 653.64 | 57.96 | 3 |
| Shoes | 754.92 | 88.08 | 3 |
| Gear | 461.36 | 113.61 | 2 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `MAXIFS`, `MINIFS`, `COUNTIFS` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
