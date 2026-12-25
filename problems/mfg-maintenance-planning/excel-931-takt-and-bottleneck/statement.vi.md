# Takt time và bottleneck

> Chủ đề: **Bảo trì và kế hoạch sản xuất** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Giám đốc muốn mua thêm một buồng sơn. Trước hết hãy tìm xem trạm nào thật sự giới hạn cả chuyền.

## Dữ liệu

**Sheet `stations`** — 6 trạm ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `station` | văn bản | Trạm |
| B | `cycle_s` | số (nguyên) | Số giây mỗi xe tại một vị trí |
| C | `workplaces` | số (nguyên) | Số vị trí song song |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `available_min` | số (nguyên) | Số phút làm việc mỗi ngày |
| B | `demand` | số (nguyên) | Số xe được đặt mỗi ngày |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `stations` một dòng đáp án; `station` là tham chiếu tới `stations!A2`, `stations!A3`…

## Yêu cầu

- `effective_cycle_s` = `cycle_s` ÷ `workplaces`.
- `capacity` = `available_min` × 60 ÷ cycle hiệu dụng, làm tròn **xuống**.
- `load` = cycle hiệu dụng ÷ takt time (`available_min` × 60 ÷ `demand`). `role`: cycle dài nhất → `Bottleneck`; load trên 1 → `Too slow`; còn lại `OK`.

## Kết quả

Bảng đáp án (vùng A1:E7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `station` | Trạm |
| 2 | `effective_cycle_s` | số giây mỗi xe của cả trạm, 1 chữ số |
| 3 | `capacity` | số xe mỗi ngày, làm tròn xuống |
| 4 | `load` | cycle hiệu dụng ÷ takt time, 3 chữ số |
| 5 | `role` | Bottleneck, Too slow hoặc OK |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| station | effective_cycle_s | capacity | load | role |
|---|---|---|---|---|
| Weld | 69.5 | 388 | 0.695 | OK |
| Paint | 47 | 574 | 0.47 | OK |
| Wheels | 78 | 346 | 0.78 | OK |
| Brakes | 49 | 551 | 0.49 | OK |
| Final assembly | 109 | 247 | 1.09 | Bottleneck |
| Inspection | 77 | 350 | 0.77 | OK |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `MAX`, `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
