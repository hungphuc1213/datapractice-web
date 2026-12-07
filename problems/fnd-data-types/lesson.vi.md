# Các loại dữ liệu

Trước khi phân tích một cột, bạn cần biết nó chứa loại dữ liệu gì: điều đó quyết định phép tính nào có nghĩa và biểu đồ nào phù hợp. Bài này dừng ở mức nhận biết; khóa Xác suất thống kê sẽ đi sâu vào từng loại.

## 1. Theo cấu trúc

| Loại | Trông như thế nào | Ví dụ |
|---|---|---|
| **Structured (có cấu trúc)** | Dòng và cột cố định, mỗi giá trị có kiểu xác định | Bảng đơn hàng, giao dịch ngân hàng, một sheet Excel |
| **Semi-structured (bán cấu trúc)** | Có nhãn / key nhưng không có hình dạng bảng cố định | JSON từ event của app, XML, header của email |
| **Unstructured (phi cấu trúc)** | Không có cấu trúc định sẵn | Đánh giá của khách hàng, file ghi âm cuộc gọi, ảnh sản phẩm, PDF |

![Dữ liệu có cấu trúc, bán cấu trúc và phi cấu trúc](/lessons/fnd-data-types/by-structure.svg)

Phần lớn công việc của analyst bắt đầu từ dữ liệu có cấu trúc. Dữ liệu bán cấu trúc (ví dụ event của app lưu dạng JSON) thường được "trải phẳng" thành các cột trước.

## 2. Định tính và định lượng

- **Định tính (qualitative / categorical)**: mô tả một đặc điểm hay một nhóm: thành phố, phương thức thanh toán, hạng thành viên, "hài lòng / không hài lòng".
- **Định lượng (quantitative / numerical)**: là số đếm hoặc số đo: số đơn hàng, doanh thu, thời gian giao hàng tính bằng phút.

Một cái bẫy: giá trị viết bằng chữ số chưa chắc là định lượng. Số điện thoại, mã bưu chính và `customer_id = 10234` là **nhãn**. Cộng hay lấy trung bình chúng không có ý nghĩa gì.

## 3. Bốn thang đo

| Thang đo | Nhóm | Làm được gì | Ví dụ |
|---|---|---|---|
| **Nominal (định danh)** | Định tính | Đếm, tìm giá trị phổ biến nhất | Thành phố, danh mục sản phẩm, phương thức thanh toán |
| **Ordinal (thứ bậc)** | Định tính | Đếm và sắp thứ tự / xếp hạng | Hạng thành viên (Silver < Gold < Platinum), đánh giá 1–5 sao, trình độ học vấn |
| **Discrete (rời rạc)** | Định lượng | Đếm theo đơn vị nguyên | Số món trong giỏ hàng, số lần đăng nhập app, số con trong hộ gia đình |
| **Continuous (liên tục)** | Định lượng | Đo được bất kỳ giá trị nào trong một khoảng | Doanh thu, cân nặng, thời gian giao hàng, nhiệt độ |

![Bốn thang đo](/lessons/fnd-data-types/levels-of-measurement.svg)

Giá trị ordinal có thứ tự, nhưng khoảng cách giữa các bậc chưa chắc bằng nhau: bước từ 1 lên 2 sao không chắc có cùng ý nghĩa với bước từ 4 lên 5 sao.

## 4. Theo nguồn: first, second và third-party data

| Loại | Ai thu thập | Ví dụ với một app thương mại điện tử |
|---|---|---|
| **First-party** | Chính công ty bạn, từ khách hàng của bạn | Đơn hàng, event trong app, dữ liệu CRM |
| **Second-party** | Dữ liệu first-party của đối tác, chia sẻ trực tiếp cho bạn | Dữ liệu bán hàng do một thương hiệu bán trên sàn của bạn chia sẻ |
| **Third-party** | Bên thứ ba tổng hợp dữ liệu từ nhiều nguồn | Panel nghiên cứu thị trường, danh sách khách hàng mua lại |

Dữ liệu first-party thường đáng tin nhất và an toàn nhất về mặt pháp lý. Dữ liệu third-party cần cẩn thận hơn về chất lượng và về việc người dùng có đồng ý cho chia sẻ hay không.

## Ghi nhớ

- Theo cấu trúc: có cấu trúc, bán cấu trúc, phi cấu trúc.
- Định tính mô tả nhóm; định lượng đếm hoặc đo. Viết bằng chữ số không có nghĩa là cột số.
- Bốn thang đo: nominal, ordinal (định tính); discrete, continuous (định lượng).
- First-party là dữ liệu của chính bạn; second-party đến từ đối tác; third-party là dữ liệu mua hoặc tổng hợp.
