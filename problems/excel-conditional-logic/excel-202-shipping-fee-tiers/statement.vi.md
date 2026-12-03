# Phí giao theo bậc

> Chủ đề: **Logic điều kiện** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **FreshCart**, một start-up giao hàng tạp hóa (hư cấu). Bộ phận vận hành xuất các đơn trong ngày ra workbook và nhờ bạn biến các quy tắc kinh doanh thành công thức. Quy tắc phí: miễn phí từ `free_ship_min`; ngược lại 2.5 USD trong phạm vi 5 km và 4.5 USD nếu xa hơn.

## Dữ liệu

**Sheet `orders`** — 12 đơn hàng ở dòng 2-13 trên mọi test

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `order_id` | số (nguyên) | Mã đơn hàng |
| B | `customer_tier` | văn bản | Hạng khách hàng: Gold, Silver hoặc Basic |
| C | `order_value` | số (2 chữ số thập phân) | Giá trị giỏ hàng (USD) |
| D | `items` | số (nguyên) | Số món hàng (0 = chỉ mua thẻ quà tặng) |
| E | `delivery_km` | số (2 chữ số thập phân) | Khoảng cách từ kho (km) |
| F | `rating` | số (nguyên) | Đánh giá của khách 1-5 (trống = chưa đánh giá) |
| G | `status` | văn bản | Delivered, Late hoặc Cancelled |
| H | `promised_min` | số (nguyên) | Thời gian giao đã hứa (phút) |
| I | `actual_min` | số (nguyên) | Thời gian giao thực tế (phút) |

**Sheet `settings`** — một dòng (dòng 2): các quy tắc kinh doanh hiện tại

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `free_ship_min` | số (2 chữ số thập phân) | Giá trị giỏ hàng từ đó được miễn phí giao (USD) |
| B | `big_order_min` | số (2 chữ số thập phân) | Giá trị giỏ hàng của một đơn lớn (USD) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B13** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi đơn hàng một dòng đáp án, theo thứ tự của sheet `orders` (dòng 2 của Answer = dòng 2 của `orders`); `order_id` là tham chiếu tới `orders!A2`, `orders!A3`… (không gõ tay mã).

## Yêu cầu

- Quy tắc miễn phí (`order_value` >= `settings!$A$2` -> 0) được ưu tiên hơn khoảng cách: kiểm tra nó **trước tiên**.
- Ngược lại 2.5 khi `delivery_km` **tối đa 5** (`<= 5`, tính cả 5 km).
- Mọi đơn còn lại trả 4.5: kết thúc `IFS` bằng `TRUE, 4.5` để không đơn nào thiếu phí.

## Kết quả

Bảng đáp án (vùng A1:B13), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | `order_id` ở cùng dòng của `orders` |
| 2 | `shipping_fee` | 0, 2.5 hoặc 4.5 USD |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (12/12 dòng)

| order_id | shipping_fee |
|---|---|
| 5388 | 4.5 |
| 5389 | 0 |
| 5390 | 4.5 |
| 5391 | 0 |
| 5392 | 4.5 |
| 5393 | 4.5 |
| 5394 | 0 |
| 5395 | 4.5 |
| 5396 | 0 |
| 5397 | 0 |
| 5398 | 4.5 |
| 5399 | 0 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IFS` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
