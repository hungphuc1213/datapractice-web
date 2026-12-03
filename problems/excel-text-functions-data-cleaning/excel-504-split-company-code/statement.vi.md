# Tách mã công ty

> Chủ đề: **Hàm văn bản & làm sạch dữ liệu** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **LeadFlow**, một công ty phần mềm B2B (hư cấu). Nhân viên bán hàng gõ lead vào CRM bằng tay, nên dữ liệu xuất ra rất lộn xộn. Trước mọi báo cáo, dữ liệu phải được làm sạch bằng công thức (sheet gốc giữ nguyên). Mã công ty gói ba trường: QUỐC GIA-THÀNH PHỐ-CHI NHÁNH. Kế hoạch phân vùng cần chúng ở các cột riêng.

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

Điền công thức vào các ô được tô màu **A2:D16** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi lead một dòng đáp án, theo thứ tự của sheet `leads` (dòng 2 của Answer = dòng 2 của `leads`); `lead_id` là tham chiếu tới `leads!A2`, `leads!A3`…

## Yêu cầu

- `country` = phần **trước** dấu "-" đầu tiên (`TEXTBEFORE`), không kèm dấu gạch.
- `city` = phần **giữa** hai dấu gạch: độ dài thay đổi (HN, HCM), nên đừng đếm ký tự.
- `branch_no` = phần cuối được đổi thành **số** bằng `VALUE` (0042 -> 42).

## Kết quả

Bảng đáp án (vùng A1:D16), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `lead_id` | `lead_id` ở cùng dòng của `leads` |
| 2 | `country` | Phần trước dấu gạch đầu tiên |
| 3 | `city` | Phần giữa hai dấu gạch |
| 4 | `branch_no` | Phần cuối dạng số (0042 -> 42) |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (15/15 dòng)

| lead_id | country | city | branch_no |
|---|---|---|---|
| 4661 | VN | DN | 820 |
| 4668 | VN | HN | 208 |
| 4675 | VN | HCM | 452 |
| 4682 | TH | BKK | 521 |
| 4689 | SG | SGN | 925 |
| 4696 | VN | DN | 719 |
| 4703 | TH | BKK | 53 |
| 4710 | VN | HN | 313 |
| 4717 | SG | SGN | 14 |
| 4724 | VN | HN | 718 |
| 4731 | SG | SGN | 102 |
| 4738 | VN | HN | 237 |
| 4745 | SG | SGN | 727 |
| 4752 | VN | HCM | 121 |
| 4759 | VN | HN | 831 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `TEXTBEFORE`, `TEXTAFTER`, `VALUE` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
