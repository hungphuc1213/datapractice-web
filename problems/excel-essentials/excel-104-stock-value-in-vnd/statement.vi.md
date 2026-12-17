# Giá trị tồn kho quy đổi sang VND

> Chủ đề: **Nền tảng bảng tính & tham chiếu ô** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TrailNest**, một cửa hàng đồ dã ngoại (hư cấu) có một cửa hàng online và một cửa hàng trực tiếp. Chủ cửa hàng lưu mọi thứ trong một workbook và nhờ bạn viết vài công thức. Kế toán báo cáo tồn kho bằng VND. Tồn kho được định giá **theo giá vốn**, số tiền VND làm tròn tới hàng nghìn.

## Dữ liệu

**Sheet `products`** — 10 sản phẩm ở dòng 2-11 trên mọi test

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `product_id` | số (nguyên) | Mã sản phẩm |
| B | `product_name` | văn bản | Tên sản phẩm |
| C | `category` | văn bản | Nhóm hàng |
| D | `unit_cost` | số (2 chữ số thập phân) | Giá vốn một đơn vị (USD) |
| E | `unit_price` | số (2 chữ số thập phân) | Giá bán một đơn vị (USD, chưa VAT) |
| F | `stock_qty` | số (nguyên) | Số đơn vị trong kho (0 = hết hàng) |

**Sheet `settings`** — một dòng (dòng 2): các tham số hiện tại của cửa hàng

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `vat_rate` | số | Thuế suất VAT (0.08 = 8%) |
| B | `fx_rate` | số (nguyên) | Số VND cho 1 USD |
| C | `target_margin` | số | Biên lợi nhuận gộp mục tiêu trên giá bán (0.4 = 40%) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:C11** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi sản phẩm một dòng đáp án, theo thứ tự của sheet `products` (dòng 2 của Answer = dòng 2 của `products`); `product_id` là tham chiếu tới `products` (không gõ tay mã).

## Yêu cầu

- `stock_value_usd` = `stock_qty` × `unit_cost`: tồn kho định giá **theo giá vốn**, không theo giá bán (không làm tròn).
- `stock_value_vnd` = `stock_value_usd` × `fx_rate`, lấy tỷ giá từ `settings!B2` bằng tham chiếu **tuyệt đối**.
- Làm tròn `stock_value_vnd` tới **hàng nghìn** VND bằng `ROUND(x, -3)`.

## Kết quả

Bảng đáp án (vùng A1:C11), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_id` | `product_id` ở cùng dòng của `products` |
| 2 | `stock_value_usd` | `stock_qty` × `unit_cost` (không làm tròn) |
| 3 | `stock_value_vnd` | `stock_value_usd` × `fx_rate`, làm tròn tới hàng nghìn VND |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| product_id | stock_value_usd | stock_value_vnd |
|---|---|---|
| 820 | 0 | 0 |
| 821 | 1990.08 | 48080000 |
| 822 | 11656.33 | 281617000 |
| 826 | 4447.74 | 107457000 |
| 828 | 8321.53 | 201048000 |
| 829 | 2144.64 | 51815000 |
| 832 | 3244.92 | 78397000 |
| 834 | 9160.28 | 221312000 |
| 836 | 6535.65 | 157901000 |
| 837 | 2237.9 | 54068000 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
