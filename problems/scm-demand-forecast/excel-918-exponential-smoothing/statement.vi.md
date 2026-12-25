# San bằng hàm mũ (exponential smoothing)

> Chủ đề: **Dự báo nhu cầu** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Trung bình trượt quên tháng cũ một cách đột ngột. Exponential smoothing quên dần dần, chỉ với một tham số: alpha.

## Dữ liệu

**Sheet `demand`** — 12 tháng ở dòng 2-13

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `month` | ngày | Ngày đầu tháng |
| B | `units` | số (nguyên) | Số kiện đã gửi |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `alpha` | numeric(8,4) | Trọng số của tháng mới nhất (0.3 = 30%) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:C12** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Dòng 2 là tháng 2 (`demand!A3`). Dự báo của tháng này chính là số thực tế của tháng 1.

## Yêu cầu

- Từ tháng 3: `forecast` = `alpha` × **thực tế tháng trước** + (1 − `alpha`) × **dự báo tháng trước**, 1 chữ số.
- Không bao giờ dùng số thực tế của chính tháng đang dự báo.
- `alpha` là một thiết lập chung cho mọi tháng. `error` = `forecast` − thực tế, 1 chữ số.

## Kết quả

Bảng đáp án (vùng A1:C12), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | Tháng 2 đến tháng 12 |
| 2 | `forecast` | 1 chữ số |
| 3 | `error` | dự báo − thực tế, 1 chữ số |

**Thứ tự dòng:** Tháng 2 đến tháng 12, mỗi tháng một dòng.

## Kết quả ví dụ trên dữ liệu mẫu (11/11 dòng)

| month | forecast | error |
|---|---|---|
| 2026-02-01 | 380 | -2 |
| 2026-03-01 | 380.6 | -141.4 |
| 2026-04-01 | 423 | -119 |
| 2026-05-01 | 458.7 | 32.7 |
| 2026-06-01 | 448.9 | 56.9 |
| 2026-07-01 | 431.8 | -93.2 |
| 2026-08-01 | 459.8 | -135.2 |
| 2026-09-01 | 500.4 | 62.4 |
| 2026-10-01 | 481.7 | -161.3 |
| 2026-11-01 | 530.1 | -36.9 |
| 2026-12-01 | 541.2 | 86.2 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
