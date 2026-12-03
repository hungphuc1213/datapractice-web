# Làm sạch họ tên

> Chủ đề: **Hàm văn bản & làm sạch dữ liệu** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **LeadFlow**, một công ty phần mềm B2B (hư cấu). Nhân viên bán hàng gõ lead vào CRM bằng tay, nên dữ liệu xuất ra rất lộn xộn. Trước mọi báo cáo, dữ liệu phải được làm sạch bằng công thức (sheet gốc giữ nguyên). Việc đầu tiên: họ tên cho công cụ gửi email.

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

- `clean_name`: bỏ khoảng trắng thừa bằng `TRIM` (cả khoảng trắng kép **bên trong** tên).
- Sau đó `PROPER`: viết hoa chữ đầu, còn lại chữ thường (An Nguyen, không phải AN NGUYEN).
- `first_name` = phần trước khoảng trắng đầu tiên **của `clean_name`** (cột B): `LEFT(B2, FIND(" ", B2) - 1)`.

## Kết quả

Bảng đáp án (vùng A1:C16), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `lead_id` | `lead_id` ở cùng dòng của `leads` |
| 2 | `clean_name` | Tên có một khoảng trắng giữa các từ và Viết Hoa Chữ Đầu |
| 3 | `first_name` | Từ đầu tiên của clean_name |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (15/15 dòng)

| lead_id | clean_name | first_name |
|---|---|---|
| 8061 | Minh Nguyen | Minh |
| 8068 | Binh Ngo | Binh |
| 8075 | Khanh Nguyen | Khanh |
| 8082 | Khanh Ngo | Khanh |
| 8089 | Thao Dang | Thao |
| 8096 | Phuong Vo | Phuong |
| 8103 | Giang Hoang | Giang |
| 8110 | Quan Tran | Quan |
| 8117 | Hai Bui | Hai |
| 8124 | Nam Pham | Nam |
| 8131 | Quan Dang | Quan |
| 8138 | Dung Ngo | Dung |
| 8145 | Binh Tran | Binh |
| 8152 | Khanh Hoang | Khanh |
| 8159 | Giang Dang | Giang |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `TRIM`, `PROPER`, `FIND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
