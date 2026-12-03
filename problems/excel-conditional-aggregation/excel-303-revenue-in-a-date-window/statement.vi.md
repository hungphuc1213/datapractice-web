# Doanh thu trong một khoảng ngày

> Chủ đề: **Tổng hợp có điều kiện** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **PeakForm**, một chuỗi bán lẻ đồ thể thao (hư cấu) có cửa hàng và web shop ở bốn vùng. Dữ liệu bán hàng của quý nằm ở sheet `sales`; giao dịch bị trả hàng (`returned` = Yes) không được tính vào doanh thu. Marketing chạy một chiến dịch từ `start_date` tới `end_date` và muốn biết doanh số trong khoảng đó.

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

Điền công thức vào các ô được tô màu **A2:B2** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột.

## Yêu cầu

- Khoảng thời gian **bao gồm** `end_date`: `"<="&settings!$B$2`.
- Khoảng thời gian **bao gồm** `start_date`: `">="&settings!$A$2` (toán tử là chữ, nối với ngày bằng `&`).
- Chỉ tính giao dịch không bị trả (`returned` = "No"), ở cả hai ô.

## Kết quả

Bảng đáp án (vùng A1:B2), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `window_revenue` | Doanh thu giao dịch không bị trả từ start_date tới end_date (tính cả hai đầu) |
| 2 | `window_orders` | Số giao dịch đó |

**Thứ tự dòng:** Một dòng (dòng 2).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| window_revenue | window_orders |
|---|---|
| 1442.38 | 6 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SUMIFS`, `COUNTIFS` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
