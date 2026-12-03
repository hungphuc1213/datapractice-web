# Doanh thu online lũy kế

> Chủ đề: **Nền tảng bảng tính & tham chiếu ô** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TrailNest**, một cửa hàng đồ dã ngoại (hư cấu) có một cửa hàng online và một cửa hàng trực tiếp. Chủ cửa hàng lưu mọi thứ trong một workbook và nhờ bạn viết vài công thức. Mục tiêu online của quý được theo dõi từng tuần: chủ cửa hàng muốn xem doanh thu online lũy kế.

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

- `cumulative_online` của tuần *n* = tổng `online` của tuần 1…*n*: tăng dần theo tuần và dòng cuối là tổng cả quý.
- Dùng **một** công thức kéo xuống, vùng của nó **bắt đầu ở một ô cố định** (`$B$2`) và kết thúc ở dòng hiện tại.
- Tuần hiện tại **được tính**: tuần 1 hiện doanh thu của chính nó, không phải 0.

## Kết quả

Bảng đáp án (vùng A1:B9), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `week` | `week` ở cùng dòng của `weekly_sales` |
| 2 | `cumulative_online` | Tổng `online` từ tuần 1 đến hết tuần này |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| week | cumulative_online |
|---|---|
| 1 | 4058.61 |
| 2 | 7869.21 |
| 3 | 10810.44 |
| 4 | 12784.6 |
| 5 | 17297.54 |
| 6 | 18819.94 |
| 7 | 24822.2 |
| 8 | 27077.65 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SUM` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
