# Tỷ trọng doanh thu online của từng tuần

> Chủ đề: **Nền tảng bảng tính & tham chiếu ô** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TrailNest**, một cửa hàng đồ dã ngoại (hư cấu) có một cửa hàng online và một cửa hàng trực tiếp. Chủ cửa hàng lưu mọi thứ trong một workbook và nhờ bạn viết vài công thức. Để tìm ra những tuần gánh cả quý, chủ cửa hàng muốn biết tỷ trọng của từng tuần trong tổng doanh thu online.

## Dữ liệu

**Sheet `weekly_sales`** — 8 tuần ở dòng 2-9 trên mọi test

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `week` | số (nguyên) | Số thứ tự tuần trong quý |
| B | `online` | số (2 chữ số thập phân) | Doanh thu cửa hàng online (USD) |
| C | `in_store` | số (2 chữ số thập phân) | Doanh thu cửa hàng trực tiếp (USD) |
| D | `returns` | số (2 chữ số thập phân) | Tiền hoàn trả cho khách (USD) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B9** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi tuần một dòng đáp án, theo thứ tự của `weekly_sales`; `week` là tham chiếu tới `weekly_sales`.

## Yêu cầu

- `online_share` = `online` của tuần ÷ tổng doanh thu **online** của 8 tuần (không phải tổng mọi kênh).
- Vùng tính tổng không được dịch chuyển khi kéo xuống: khóa bằng `$` (`$B$2:$B$9`). 8 tỷ trọng cộng lại bằng 1.
- Giữ tỷ trọng ở dạng **số thập phân** làm tròn **4 chữ số** (0.1234, hiển thị 12.34%): không nhân với 100.

## Kết quả

Bảng đáp án (vùng A1:B9), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `week` | `week` ở cùng dòng của `weekly_sales` |
| 2 | `online_share` | `online` của tuần ÷ tổng `online` 8 tuần, 4 chữ số thập phân (0.1234 = 12.34%) |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| week | online_share |
|---|---|
| 1 | 0.119 |
| 2 | 0.1776 |
| 3 | 0.1025 |
| 4 | 0.1603 |
| 5 | 0.0838 |
| 6 | 0.0983 |
| 7 | 0.0904 |
| 8 | 0.1681 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SUM`, `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
