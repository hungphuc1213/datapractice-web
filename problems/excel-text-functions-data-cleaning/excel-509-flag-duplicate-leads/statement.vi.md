# Đánh dấu lead bị trùng

> Chủ đề: **Hàm văn bản & làm sạch dữ liệu** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **LeadFlow**, một công ty phần mềm B2B (hư cấu). Nhân viên bán hàng gõ lead vào CRM bằng tay, nên dữ liệu xuất ra rất lộn xộn. Trước mọi báo cáo, dữ liệu phải được làm sạch bằng công thức (sheet gốc giữ nguyên). Một số lead bị nhập hai lần. Lần nhập đầu được giữ, các bản sao sau phải được đánh dấu.

## Dữ liệu

**Sheet `leads`** — 15 lead ở dòng 2-16 trên mọi test

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `lead_id` | số (nguyên) | Mã lead |
| B | `full_name` | văn bản | Họ tên như được gõ (hoa thường và khoảng trắng lộn xộn) |
| C | `email` | văn bản | Email như được gõ (có thể có chữ hoa và khoảng trắng) |
| D | `phone` | văn bản | Số điện thoại đủ kiểu: khoảng trắng, gạch ngang, dấu chấm, +84 |
| E | `company_code` | văn bản | QUỐC GIA-THÀNH PHỐ-CHI NHÁNH, vd. VN-HCM-0042 (mã thành phố có 2 hoặc 3 chữ) |
| F | `amount_text` | văn bản | Giá trị deal lưu dạng chữ, vd. "1,250.50 USD" (trống = chưa biết) |
| G | `tag1` | văn bản | Thẻ thứ nhất (có thể trống) |
| H | `tag2` | văn bản | Thẻ thứ hai (có thể trống) |
| I | `tag3` | văn bản | Thẻ thứ ba (có thể trống) |
| J | `ref` | văn bản | Chuỗi theo dõi key=value|key=value… (các key theo thứ tự bất kỳ) |
| K | `notes` | văn bản | Ghi chú tự do của nhân viên bán hàng |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:C16** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi lead một dòng đáp án, theo thứ tự của sheet `leads` (dòng 2 của Answer = dòng 2 của `leads`); `lead_id` là tham chiếu tới `leads!A2`, `leads!A3`…

## Yêu cầu

- `occurrence` đếm email từ dòng 2 **tới dòng hiện tại thôi** (vùng mở rộng dần), nên lần nhập đầu được 1.
- Điểm đầu của vùng cố định, điểm cuối di chuyển: `leads!$C$2:C2`.
- `status` = "Duplicate" khi `occurrence` **lớn hơn 1**, ngược lại "Unique".

## Kết quả

Bảng đáp án (vùng A1:C16), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `lead_id` | `lead_id` ở cùng dòng của `leads` |
| 2 | `occurrence` | Email đã xuất hiện bao nhiêu lần tính tới dòng này (kể cả dòng này) |
| 3 | `status` | "Duplicate" từ lần xuất hiện thứ 2, ngược lại "Unique" |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (15/15 dòng)

| lead_id | occurrence | status |
|---|---|---|
| 4549 | 1 | Unique |
| 4556 | 1 | Unique |
| 4563 | 1 | Unique |
| 4570 | 1 | Unique |
| 4577 | 1 | Unique |
| 4584 | 2 | Duplicate |
| 4591 | 1 | Unique |
| 4598 | 1 | Unique |
| 4605 | 1 | Unique |
| 4612 | 1 | Unique |
| 4619 | 3 | Duplicate |
| 4626 | 1 | Unique |
| 4633 | 1 | Unique |
| 4640 | 4 | Duplicate |
| 4647 | 2 | Duplicate |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `COUNTIF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
