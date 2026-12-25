# Safety stock và reorder point

> Chủ đề: **Hoạch định tồn kho** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Đặt hàng quá trễ thì hết hàng, đặt quá sớm thì chôn vốn. Reorder point cho biết khi nào cần đặt.

## Dữ liệu

**Sheet `stock`** — 8 sản phẩm ở dòng 2-9

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `sku` | văn bản | Sản phẩm |
| B | `daily_demand` | số (nguyên) | Lượng bán trung bình mỗi ngày |
| C | `demand_sd` | số (nguyên) | Độ lệch chuẩn của nhu cầu ngày |
| D | `lead_time_days` | số (nguyên) | Số ngày từ lúc đặt đến lúc nhận hàng |
| E | `on_hand` | số (nguyên) | Số lượng trong kho |
| F | `on_order` | số (nguyên) | Số lượng đã đặt, chưa nhận |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `z` | số | Hệ số phục vụ: 1.65 bảo vệ khoảng 95% chu kỳ |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D9** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `stock` một dòng đáp án; `sku` là tham chiếu tới `stock!A2`, `stock!A3`…

## Yêu cầu

- `safety_stock` = `z` × `demand_sd` × √`lead_time_days`, làm tròn **lên**.
- `reorder_point` = `daily_demand` × `lead_time_days` + `safety_stock`.
- `decision` = `Order` khi `on_hand` + `on_order` ≤ `reorder_point`, ngược lại `Wait`.

## Kết quả

Bảng đáp án (vùng A1:D9), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `sku` | Sản phẩm |
| 2 | `safety_stock` | lượng đệm, làm tròn lên |
| 3 | `reorder_point` | mức tồn kích hoạt đặt hàng |
| 4 | `decision` | Order hoặc Wait |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| sku | safety_stock | reorder_point | decision |
|---|---|---|---|
| SKU-01 | 52 | 268 | Order |
| SKU-02 | 19 | 104 | Wait |
| SKU-03 | 17 | 281 | Wait |
| SKU-04 | 33 | 441 | Order |
| SKU-05 | 60 | 240 | Wait |
| SKU-06 | 8 | 100 | Wait |
| SKU-07 | 10 | 114 | Wait |
| SKU-08 | 42 | 532 | Order |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SQRT`, `ROUNDUP` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
