# Thống kê doanh thu online

> Chủ đề: **Nền tảng bảng tính & tham chiếu ô** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TrailNest**, một cửa hàng đồ dã ngoại (hư cấu) có một cửa hàng online và một cửa hàng trực tiếp. Chủ cửa hàng lưu mọi thứ trong một workbook và nhờ bạn viết vài công thức. Cửa hàng online đóng cửa bảo trì vài tuần: các tuần đó có ô `online` **trống** (không phải 0).

## Dữ liệu

**Sheet `weekly_sales`** — 8 tuần ở dòng 2-9 trên mọi test

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `week` | số (nguyên) | Số thứ tự tuần trong quý |
| B | `online` | số (2 chữ số thập phân) | Doanh thu online (USD); **trống** khi tuần đó cửa hàng online đóng cửa |
| C | `in_store` | số (2 chữ số thập phân) | Doanh thu cửa hàng trực tiếp (USD) |
| D | `returns` | số (2 chữ số thập phân) | Tiền hoàn trả cho khách (USD) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D2** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột.

## Yêu cầu

- `avg_online`: trung bình `online` bằng `AVERAGE`, làm tròn 2 chữ số thập phân. **Tuần trống (đóng cửa) không được tính vào trung bình.**
- `max_online` / `min_online`: giá trị `online` cao nhất và thấp nhất qua **cả 8 tuần** (`MAX`, `MIN` trên dòng 2-9).
- `weeks_open`: số tuần **có doanh thu online** (`COUNT` chỉ đếm ô chứa số; header và ô trống không phải là tuần).

## Kết quả

Bảng đáp án (vùng A1:D2), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `avg_online` | Doanh thu online trung bình mỗi tuần trong các tuần mở cửa, 2 chữ số thập phân |
| 2 | `max_online` | Tuần online cao nhất |
| 3 | `min_online` | Tuần online thấp nhất (không tính tuần đóng cửa) |
| 4 | `weeks_open` | Số tuần có doanh thu online |

**Thứ tự dòng:** Một dòng (dòng 2).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| avg_online | max_online | min_online | weeks_open |
|---|---|---|---|
| 5633.63 | 8002.54 | 2770.2 | 6 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `AVERAGE`, `MAX`, `MIN`, `COUNT` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
