# Làm quen Power BI

Power BI là công cụ BI (Business Intelligence) phổ biến nhất ở các doanh nghiệp hiện nay. Với Power BI, một Data Analyst đi được trọn quy trình: lấy dữ liệu từ nhiều nguồn, làm sạch, nối các bảng thành một mô hình, viết công thức tính KPI rồi trình bày thành dashboard mà người khác tự lọc, tự xem được. Chủ đề này giúp bạn cài đặt công cụ, làm quen giao diện và nắm quy trình 5 bước mà cả khóa sẽ đi theo.

Trong khóa, bạn làm việc với **UrbanCart**, một sàn thương mại điện tử hư cấu bán đồ điện tử, gia dụng, thời trang, làm đẹp và thể thao trong hai năm 2024-2025. Mọi số liệu đều được tạo ra cho khóa học.

## Bài 0. Học Power BI ngay trên trình duyệt

Khóa học này **không cần cài Power BI Desktop**: mọi bài thực hành làm ngay trên web, dùng Windows, MacBook hay máy tính bảng đều được.

| Phần | Trong Power BI Desktop | Trên web của khóa |
|---|---|---|
| Power Query (chủ đề 2) | Ribbon Home / Transform / Add Column, danh sách Applied Steps | **Trình xây query**: thêm từng bước (Source, Trim, Replace Values, Merge...), giống hệt tên trong Power BI |
| DAX (chủ đề 3-6) | Thanh công thức New measure / New column | **Editor DAX**: viết `Tên measure = công thức`, hệ thống dựng visual và chấm |
| Dữ liệu | File Excel / CSV | Tab **Data** của mỗi bài: xem trước các bảng UrbanCart |

Mỗi bài có hai nút:

- **Chạy thử**: chạy bài của bạn trên dữ liệu của Test 1 và hiện bảng kết quả (bảng sau các bước Power Query, hoặc visual tính từ measure DAX của bạn).
- **Nộp bài**: chấm trên Test 1 và trên một bộ dữ liệu UrbanCart **ẩn** (khác số liệu, cùng cấu trúc). Vì vậy công thức phải đúng thật, gõ sẵn con số sẽ không qua.

Kỹ năng học ở đây dùng nguyên vẹn khi bạn mở Power BI Desktop ở công ty: tên các bước Power Query và cú pháp DAX giống hệt.

> **[Ảnh cần chụp]** Một bài DAX trên web: đề bài bên trái, editor DAX và kết quả Chạy thử bên phải.

## Bài 1. Power BI là gì

**BI (Business Intelligence)** là quá trình biến dữ liệu thô thành thông tin giúp ra quyết định. Excel cũng làm được báo cáo, nhưng Power BI khác ở bốn điểm:

| | Excel | Power BI |
|---|---|---|
| Dung lượng | Khoảng 1 triệu dòng mỗi sheet, chậm dần khi file lớn | Hàng chục triệu dòng nhờ engine nén dữ liệu (VertiPaq) |
| Nhiều bảng | VLOOKUP / XLOOKUP từng cột sang | Nối bảng bằng **relationship**, không cần chép cột |
| Cập nhật | Dán dữ liệu mới, sửa lại công thức | Bấm **Refresh**: Power Query chạy lại mọi bước làm sạch |
| Chia sẻ | Gửi file qua lại | Publish một bản, người xem tự lọc trên web hoặc điện thoại |

Hệ sinh thái Power BI gồm ba phần:

- **Power BI Desktop**: ứng dụng miễn phí trên Windows để xây report (làm sạch, mô hình, DAX, visual). Các bài trong khóa mô phỏng phần này ngay trên web.
- **Power BI Service** (app.powerbi.com): nơi publish, chia sẻ và lên lịch refresh report. Cần **email công ty hoặc trường học**: Gmail, Outlook.com không đăng ký được.
- **Power BI Mobile**: app xem report trên điện thoại.

DA dùng Power BI để làm dashboard theo dõi KPI (doanh thu, đơn hàng, tỷ lệ chuyển đổi), báo cáo định kỳ tự cập nhật, và để trả lời nhanh các câu hỏi ad-hoc bằng cách lọc, drill down trên dashboard.

## Bài 2. Giao diện

Thanh bên trái có ba view chính:

| View | Dùng để |
|---|---|
| **Report view** | Kéo thả visual, thiết kế trang báo cáo |
| **Table view** (trước đây là Data view) | Xem dữ liệu từng bảng, đọc số dòng, tạo calculated column |
| **Model view** | Xem các bảng và relationship giữa chúng |

Bên phải Report view có ba pane:

- **Data** (trước đây là Fields): danh sách bảng, cột và measure. Biểu tượng Σ là cột số, biểu tượng máy tính bỏ túi là measure.
- **Visualizations**: chọn loại biểu đồ, kéo cột vào các ô (X-axis, Y-axis, Legend, Values...) và định dạng visual (biểu tượng cọ vẽ).
- **Filters**: bộ lọc cho một visual, một trang hoặc cả report.

Ngoài ra, **Power Query Editor** là một cửa sổ riêng (Home → **Transform data**), nơi làm sạch dữ liệu trước khi nạp vào mô hình.

> **[Ảnh cần chụp]** Giao diện Report view, đánh số 1-5: ba view bên trái, pane Data, pane Visualizations, pane Filters, ribbon.

## Bài 3. Quy trình 5 bước

Mọi report Power BI đều đi qua 5 bước, và cả khóa học cũng đi theo thứ tự này:

1. **Get data**: kết nối nguồn dữ liệu (Excel, CSV, database...). → Chủ đề 2.
2. **Transform**: làm sạch và định hình dữ liệu trong Power Query. → Chủ đề 2.
3. **Model**: nối bảng bằng relationship, tạo bảng Date. → Chủ đề 3.
4. **Calculate & Visualize**: viết measure DAX, dựng visual. → Chủ đề 4, 5.
5. **Share**: lưu, xuất và chia sẻ report. → Chủ đề 6.

### Ví dụ: 5 bước trên dữ liệu UrbanCart

1. **Get data**: bảng `orders_raw` được xuất từ hệ thống bán hàng.
2. **Transform**: xóa đơn trùng, chuẩn hóa cột `status` (`completed`, ` Completed ` → `Completed`).
3. **Model**: nối `fact_orders` với `dim_customer`, `dim_product`, `dim_channel`, `dim_date`.
4. **Calculate & Visualize**: measure `Revenue` = tổng doanh số đơn Completed, hiện theo tháng và theo category.
5. **Share**: trang Sales Overview gửi cho CEO, CEO tự bấm slicer để lọc.

Khi bạn bấm vào cột năm 2025 trên một biểu đồ, các visual khác cùng trang tự lọc theo năm đó. Đây là **cross-filter**, sức mạnh lớn nhất của dashboard tương tác.

## Cách làm bài tập trong khóa

- **Bài Power Query** (chủ đề 2): xây query bằng các bước, kết quả là một bảng. Hệ thống so bảng của bạn với bảng mong đợi (không quan tâm thứ tự dòng).
- **Bài DAX** (chủ đề 3-6): viết measure / calculated column. Đề bài mô tả một visual (hàng, slicer, giá trị); hệ thống dựng visual đó bằng measure của bạn và so với đáp án.

Nếu chưa đúng, kết quả cho biết sai ở đâu: thiếu cột, thừa / thiếu dòng hay sai giá trị ở cột nào, kèm gợi ý về lỗi hay gặp.
