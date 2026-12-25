# Dự báo bằng trung bình trượt ba tháng

> Chủ đề: **Dự báo nhu cầu** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Số tài xế của tháng sau phụ thuộc vào số kiện hàng. Hãy bắt đầu bằng cách dự báo đơn giản nhất rồi đo xem nó sai bao nhiêu.

## Dữ liệu

**Sheet `demand`** — 12 tháng ở dòng 2-13

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `month` | ngày | Ngày đầu tháng |
| B | `units` | số (nguyên) | Số kiện đã gửi |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D10** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Dòng 2 là tháng 4: tháng đầu tiên có đủ ba tháng trước đó.

## Yêu cầu

- `forecast` = trung bình của **ba tháng liền trước**, 1 chữ số. Dự báo tháng 4 dùng tháng 1 đến tháng 3.
- `error` = `forecast` − thực tế, 1 chữ số: số dương nghĩa là đã xếp dư tài xế.
- `abs_pct_error` = giá trị tuyệt đối của `error` ÷ số kiện **thực tế**, 4 chữ số.

## Kết quả

Bảng đáp án (vùng A1:D10), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | Tháng 4 đến tháng 12 (`demand!A5`…) |
| 2 | `forecast` | trung bình ba tháng liền trước, 1 chữ số |
| 3 | `error` | dự báo − thực tế, 1 chữ số |
| 4 | `abs_pct_error` | |sai số| ÷ thực tế, 4 chữ số |

**Thứ tự dòng:** Tháng 4 đến tháng 12, mỗi tháng một dòng.

## Kết quả ví dụ trên dữ liệu mẫu (9/9 dòng)

| month | forecast | error | abs_pct_error |
|---|---|---|---|
| 2026-04-01 | 351.7 | -67.3 | 0.1606 |
| 2026-05-01 | 349.7 | 65.7 | 0.2313 |
| 2026-06-01 | 328.3 | 8.3 | 0.0259 |
| 2026-07-01 | 341 | 77 | 0.2917 |
| 2026-08-01 | 289.3 | -165.7 | 0.3642 |
| 2026-09-01 | 346.3 | 5.3 | 0.0155 |
| 2026-10-01 | 353.3 | 2.3 | 0.0066 |
| 2026-11-01 | 382.3 | -9.7 | 0.0247 |
| 2026-12-01 | 361.3 | 5.3 | 0.0149 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `AVERAGE`, `ABS` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
