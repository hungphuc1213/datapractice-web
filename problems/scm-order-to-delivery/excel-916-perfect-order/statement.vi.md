# Tỷ lệ đơn hàng hoàn hảo

> Chủ đề: **Từ đơn hàng đến giao hàng** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Mỗi bộ phận báo cáo khoảng 95% và rất tự hào. Còn khách cần cả bốn khâu cùng thành công trên một đơn.

## Dữ liệu

**Sheet `hubs`** — 6 hub ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `hub` | văn bản | Hub |
| B | `orders` | số (nguyên) | Số đơn |
| C | `on_time` | số (nguyên) | Đơn đúng hẹn |
| D | `complete` | số (nguyên) | Đơn đủ hàng |
| E | `undamaged` | số (nguyên) | Đơn không hư hỏng |
| F | `correct_invoice` | số (nguyên) | Đơn đúng hóa đơn |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `hubs` một dòng đáp án; `hub` là tham chiếu tới `hubs!A2`, `hubs!A3`…

## Yêu cầu

- `perfect_rate` = **tích** của bốn tỷ lệ (từng khâu ÷ `orders`), 4 chữ số. Cách này giả định các lỗi độc lập với nhau.
- `perfect_orders` = `orders` × `perfect_rate`, 0 chữ số.
- `weakest_step` = tên cột của khâu có giá trị **thấp nhất**, ví dụ `on_time`.

## Kết quả

Bảng đáp án (vùng A1:D7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `hub` | Hub |
| 2 | `perfect_rate` | 4 chữ số |
| 3 | `perfect_orders` | số đơn ước tính, 0 chữ số |
| 4 | `weakest_step` | tên cột của khâu yếu nhất |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| hub | perfect_rate | perfect_orders | weakest_step |
|---|---|---|---|
| Ha Noi | 0.737 | 2185 | complete |
| Hai Phong | 0.7372 | 570 | on_time |
| Da Nang | 0.7244 | 1485 | complete |
| Hue | 0.7132 | 735 | correct_invoice |
| Can Tho | 0.7803 | 1698 | on_time |
| Ho Chi Minh | 0.7398 | 1650 | undamaged |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `INDEX`, `MATCH` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
