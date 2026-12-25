# Ai trả hóa đơn viện phí?

> Chủ đề: **Thanh toán bảo hiểm và doanh thu** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Hóa đơn 10 triệu không có nghĩa là thu được 10 triệu. Hãy chia mỗi hóa đơn cho bên bảo hiểm, bệnh nhân và phần bệnh viện phải tự chịu.

## Dữ liệu

**Sheet `bills`** — 6 hóa đơn ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `bill` | văn bản | Hóa đơn |
| B | `insurer` | văn bản | Bên bảo hiểm, `None` = bệnh nhân không có bảo hiểm |
| C | `charge` | số (nguyên) | Số tiền bệnh viện tính (nghìn VND) |
| D | `tariff` | số (nguyên) | Mức tối đa bên bảo hiểm chấp nhận (nghìn VND) |
| E | `cost` | số (nguyên) | Chi phí điều trị (nghìn VND) |

**Sheet `insurers`** — 3 bên bảo hiểm ở dòng 2-4

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `insurer` | văn bản | Bên bảo hiểm |
| B | `coverage` | numeric(8,4) | Tỷ lệ bên bảo hiểm chi trả (0.8 = 80%) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:F7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `bills` một dòng đáp án; `bill` là tham chiếu tới `bills!A2`, `bills!A3`…

## Yêu cầu

- `approved` = giá trị nhỏ hơn giữa `charge` và `tariff`. Bệnh nhân không có bảo hiểm (`None`) phải trả toàn bộ số tiền.
- `insurer_pays` = approved × tỷ lệ chi trả của bên bảo hiểm, bằng 0 khi không có bảo hiểm.
- `margin` dùng số tiền được chấp nhận, vì phần còn lại không bao giờ thu được.

## Kết quả

Bảng đáp án (vùng A1:F7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `bill` | Hóa đơn |
| 2 | `approved` | số tiền được chấp nhận |
| 3 | `insurer_pays` | số tiền được chấp nhận × tỷ lệ chi trả, 0 chữ số |
| 4 | `patient_pays` | phần còn lại của số tiền được chấp nhận |
| 5 | `written_off` | phần đã tính nhưng không ai trả |
| 6 | `margin` | số tiền được chấp nhận − chi phí |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| bill | approved | insurer_pays | patient_pays | written_off | margin |
|---|---|---|---|---|---|
| BL-101 | 8000 | 6400 | 1600 | 2000 | -1000 |
| BL-102 | 25000 | 17500 | 7500 | 0 | 7500 |
| BL-103 | 17900 | 16110 | 1790 | 2000 | 2975 |
| BL-104 | 15500 | 12400 | 3100 | 0 | 3100 |
| BL-105 | 5200 | 0 | 5200 | 0 | 1560 |
| BL-106 | 9200 | 6440 | 2760 | 4000 | 1280 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
