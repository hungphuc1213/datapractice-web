# Giá niêm yết đã gồm VAT

> Chủ đề: **Nền tảng bảng tính & tham chiếu ô** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TrailNest**, một cửa hàng đồ dã ngoại (hư cấu) có một cửa hàng online và một cửa hàng trực tiếp. Chủ cửa hàng lưu mọi thứ trong một workbook và nhờ bạn viết vài công thức. Nhãn trên kệ phải ghi giá **đã gồm VAT**. Thuế suất nằm ở một ô của sheet `settings` để chủ cửa hàng chỉ cần sửa một lần cho cả cửa hàng.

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

Điền công thức vào các ô được tô màu **A2:B11** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi sản phẩm một dòng đáp án, theo thứ tự của sheet `products` (dòng 2 của Answer = dòng 2 của `products`); `product_id` là tham chiếu tới `products` (không gõ tay mã).

## Yêu cầu

- `price_with_vat` = `unit_price` × (1 + `vat_rate`): giá **đã gồm** thuế, không phải tiền thuế.
- Lấy thuế suất từ `settings!A2` bằng tham chiếu **tuyệt đối** (`settings!$A$2`) để nó không dịch chuyển khi kéo xuống. Không gõ tay thuế suất.
- Làm tròn giá **cuối cùng** tới **2 chữ số thập phân** bằng `ROUND(..., 2)` (làm tròn kết quả, không làm tròn giá trước khi cộng thuế).

## Kết quả

Bảng đáp án (vùng A1:B11), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_id` | `product_id` ở cùng dòng của `products` |
| 2 | `price_with_vat` | `unit_price` × (1 + `vat_rate`), làm tròn 2 chữ số thập phân |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| product_id | price_with_vat |
|---|---|
| 330 | 155.16 |
| 331 | 53.12 |
| 334 | 201.25 |
| 336 | 163.92 |
| 338 | 291.26 |
| 339 | 169.34 |
| 340 | 51.54 |
| 344 | 108.11 |
| 345 | 59.71 |
| 348 | 223.74 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
