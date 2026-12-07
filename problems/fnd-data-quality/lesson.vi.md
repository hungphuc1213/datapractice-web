# Chất lượng dữ liệu & governance

"Garbage in, garbage out": một câu query hoàn hảo trên dữ liệu kém sẽ cho ra một đáp án sai mà trông rất chắc chắn. Bài này cho bạn bộ từ vựng để mô tả chính xác các vấn đề dữ liệu, và cho biết ai chịu trách nhiệm sửa chúng.

## 1. Sáu chiều chất lượng dữ liệu

| Chiều | Câu hỏi | Ví dụ vấn đề |
|---|---|---|
| **Completeness (đầy đủ)** | Dữ liệu cần có đã đủ chưa? | 20% khách hàng không có thành phố; thiếu đơn hôm qua của một cửa hàng |
| **Accuracy (chính xác)** | Giá trị có khớp với thực tế không? | Năm sinh của khách là 1890; giá bị gõ thành 5.500.000 thay vì 55.000 |
| **Consistency (nhất quán)** | Cùng một thông tin có được ghi giống nhau ở mọi nơi không? | "HCMC", "Ho Chi Minh", "TP.HCM" trong cùng một cột; doanh thu lệch giữa CRM và warehouse |
| **Timeliness (kịp thời)** | Dữ liệu có được cập nhật khi cần dùng không? | Dashboard doanh số buổi sáng vẫn hiển thị số của hôm kia |
| **Validity (hợp lệ)** | Giá trị có đúng định dạng và quy tắc không? | Email không có "@"; ngày đặt hàng ở tương lai; số lượng âm |
| **Uniqueness (duy nhất)** | Mỗi đối tượng thực tế có được ghi đúng một lần không? | Cùng một đơn xuất hiện hai lần sau khi pipeline chạy lại; một khách hàng có ba tài khoản |

![Sáu chiều chất lượng dữ liệu](/lessons/fnd-data-quality/quality-dimensions.svg)

Gọi đúng tên chiều giúp bạn báo lỗi rõ ràng ("lỗi validity: 312 đơn có ngày giao trước ngày đặt") thay vì "dữ liệu bị sai".

## 2. Cách phát hiện vấn đề nhanh

Trước khi phân tích, hãy chạy vài bước kiểm tra:

- Đếm số dòng và so với kỳ vọng (hôm qua, tuần trước, một nguồn khác).
- Đếm số giá trị bị thiếu ở mỗi cột.
- Đếm bản ghi trùng trên cột lẽ ra phải duy nhất.
- Xem giá trị nhỏ nhất và lớn nhất của các cột số và ngày.
- Liệt kê các giá trị khác nhau của cột phân loại.

Những bước này chỉ mất vài phút nhưng bắt được phần lớn lỗi. Các bài Data Cleaning trong khóa SQL, Excel và Python hướng dẫn cách làm.

## 3. Data governance

**Data governance** là tập hợp vai trò, quy tắc và tài liệu giúp dữ liệu đáng tin cậy và được dùng đúng cách. Ba thành phần quan trọng nhất với analyst:

- **Data owner**: người hoặc team chịu trách nhiệm về một bộ dữ liệu (ví dụ team thanh toán sở hữu dữ liệu giao dịch). Khi bạn phát hiện lỗi, data owner quyết định cách sửa tận gốc.
- **Data dictionary (từ điển dữ liệu)**: tài liệu mô tả mọi bảng và cột: ý nghĩa, kiểu, giá trị cho phép, nguồn, người sở hữu, thời điểm cập nhật. Nó trả lời "`status = 3` nghĩa là gì?" mà không cần đi hỏi từng người.
- **Định nghĩa chỉ số (metric definition)**: một công thức thống nhất cho mỗi KPI ("người dùng hoạt động = mở app ít nhất một lần trong 30 ngày gần nhất"), để mọi team báo cáo cùng một con số.

Ví dụ một dòng trong data dictionary:

| Cột | Kiểu | Ý nghĩa | Giá trị cho phép | Owner |
|---|---|---|---|---|
| `orders.status` | text | Trạng thái mới nhất của đơn | `pending`, `completed`, `cancelled`, `refunded` | Team đơn hàng |

## Ghi nhớ

- Sáu chiều: đầy đủ, chính xác, nhất quán, kịp thời, hợp lệ, duy nhất.
- Chạy kiểm tra nhanh (số dòng, giá trị thiếu, bản ghi trùng, min / max, giá trị khác nhau) trước khi phân tích.
- Governance: data owner sửa lỗi tận gốc; data dictionary và định nghĩa chỉ số giúp mọi người hiểu cùng một ý nghĩa.
