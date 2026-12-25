# Turnover quy năm theo phòng ban

> Chủ đề: **Nhân sự và tỷ lệ nghỉ việc** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Số liệu chỉ gồm một phần của năm. Ban lãnh đạo so với tỷ lệ cả năm ngoái, nên phải quy đổi ra năm.

## Dữ liệu

**Sheet `departments`** — 6 phòng ban ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `department` | văn bản | Phòng ban |
| B | `start_headcount` | số (nguyên) | Headcount đầu kỳ |
| C | `joined` | số (nguyên) | Vào làm trong kỳ |
| D | `voluntary` | số (nguyên) | Số người tự xin nghỉ |
| E | `other_leavers` | số (nguyên) | Số người nghỉ khác |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `months` | số (nguyên) | Độ dài kỳ tính bằng tháng |
| B | `alarm` | số | Báo động khi tỷ lệ tự nguyện mỗi năm vượt mức này |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:E7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `departments` một dòng đáp án; `department` là tham chiếu tới `departments!A2`, `departments!A3`…

## Yêu cầu

- Tỷ lệ dùng headcount **bình quân**: (đầu kỳ + cuối kỳ) ÷ 2.
- Quy năm: × 12 ÷ `months`.
- `status` = `Alarm` khi tỷ lệ **tự nguyện** vượt `alarm`.

## Kết quả

Bảng đáp án (vùng A1:E7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `department` | Phòng ban |
| 2 | `end_headcount` | headcount cuối kỳ |
| 3 | `annual_turnover` | mọi người nghỉ ÷ headcount bình quân, quy năm, 4 chữ số |
| 4 | `annual_voluntary` | tương tự, chỉ tính người tự xin nghỉ |
| 5 | `status` | Alarm hoặc OK |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| department | end_headcount | annual_turnover | annual_voluntary | status |
|---|---|---|---|---|
| Engineering | 187 | 0.1586 | 0.1133 | OK |
| Sales | 82 | 0.2588 | 0.2118 | Alarm |
| Support | 37 | 0.8511 | 0.5957 | Alarm |
| Finance | 16 | 0.375 | 0.25 | Alarm |
| Marketing | 21 | 0.5833 | 0.5833 | Alarm |
| Operations | 116 | 0.0511 | 0.0511 | OK |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND`, `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
