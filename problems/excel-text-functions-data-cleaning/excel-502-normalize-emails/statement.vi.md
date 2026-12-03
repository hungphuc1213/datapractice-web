# Chuẩn hóa email và tên miền

> Chủ đề: **Hàm văn bản & làm sạch dữ liệu** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **LeadFlow**, một công ty phần mềm B2B (hư cấu). Nhân viên bán hàng gõ lead vào CRM bằng tay, nên dữ liệu xuất ra rất lộn xộn. Trước mọi báo cáo, dữ liệu phải được làm sạch bằng công thức (sheet gốc giữ nguyên). Công cụ email từ chối địa chỉ có chữ hoa hoặc khoảng trắng, và marketing muốn biết lead dùng tên miền nào.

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

- `email_clean` ở dạng **chữ thường** (`LOWER`).
- Bỏ **mọi** khoảng trắng, kể cả quanh dấu @: `SUBSTITUTE(text, " ", "")`.
- `domain` = phần **sau** "@" của `email_clean` (`TEXTAFTER`).

## Kết quả

Bảng đáp án (vùng A1:C16), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `lead_id` | `lead_id` ở cùng dòng của `leads` |
| 2 | `email_clean` | Email chữ thường, không có khoảng trắng |
| 3 | `domain` | Phần sau @ của email_clean |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (15/15 dòng)

| lead_id | email_clean | domain |
|---|---|---|
| 5615 | phuong.vo6@lotus.com.vn | lotus.com.vn |
| 5622 | nam.bui18@techcorp.io | techcorp.io |
| 5629 | dung.le51@techcorp.io | techcorp.io |
| 5636 | nam.pham47@lotus.com.vn | lotus.com.vn |
| 5643 | dung.tran97@techcorp.io | techcorp.io |
| 5650 | vy.pham18@techcorp.io | techcorp.io |
| 5657 | nam.hoang33@outlook.com | outlook.com |
| 5664 | giang.vo56@acme.vn | acme.vn |
| 5671 | quan.tran47@outlook.com | outlook.com |
| 5678 | chi.bui19@techcorp.io | techcorp.io |
| 5685 | an.nguyen84@lotus.com.vn | lotus.com.vn |
| 5692 | minh.hoang30@techcorp.io | techcorp.io |
| 5699 | tuan.dang88@acme.vn | acme.vn |
| 5706 | minh.bui13@lotus.com.vn | lotus.com.vn |
| 5713 | lan.ngo11@gmail.com | gmail.com |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `LOWER`, `SUBSTITUTE`, `TEXTAFTER` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
