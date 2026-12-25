# Quy trình BI & semantic model

Cuộc họp doanh thu tháng 12 của UrbanCart bế tắc chỉ vì một con số. Với cùng hai năm 2024-2025, Sales báo 3,24 tỷ đồng còn Finance báo 2,93 tỷ. Không bên nào tính sai. Sales cộng mọi đơn, Finance chỉ cộng đơn đã hoàn tất, và khoảng lệch 306 triệu đến từ chỗ hai phòng ban hiểu chữ "doanh thu" khác nhau.

![Cùng một dữ liệu, hai định nghĩa: mọi đơn và đơn hoàn tất](/pbi/visual-119.webp)

Khóa học này đi trọn một dự án BI để giải quyết đúng vấn đề đó. Ở bài đầu tiên, bạn sẽ làm quen với các lớp của một giải pháp BI, hiểu semantic model dùng để làm gì, và học cách chốt định nghĩa metric trước khi vẽ bất kỳ biểu đồ nào.

## Bốn lớp của một giải pháp BI

| Lớp | Câu hỏi cần trả lời | Trong Power BI | Sản phẩm bàn giao |
|---|---|---|---|
| Ingestion & preparation | Dữ liệu lấy từ đâu, có tin được không? | Power Query | Query đã chuẩn hóa |
| Semantic model | Các thực thể liên hệ ra sao, metric định nghĩa thế nào? | Model view, DAX | Star schema và bộ measure |
| Presentation | Người đọc cần ra quyết định gì? | Report view | Trang báo cáo |
| Distribution | Ai được xem, dữ liệu mới đến mức nào? | Power BI Service | App, phân quyền, lịch refresh |

Khi gặp một con số sai, bạn lần ngược qua các lớp này. Sửa đúng ở lớp phát sinh lỗi thì mọi báo cáo phía sau đều đúng theo. Sửa trên biểu đồ thì chỉ đúng được một chỗ.

Ví dụ báo cáo hiện hai cột cho cùng một thành phố, một cột tên "Ha Noi", một cột tên "ha noi". Biểu đồ chỉ vẽ những gì nó nhận được, còn measure thì cộng đúng, nên lỗi không nằm ở hai lớp đó. Lần tới lớp chuẩn bị dữ liệu, bạn thấy cột thành phố chưa được chuẩn hóa. Thêm một bước trong Power Query là mọi báo cáo đều đúng. Còn nếu bạn chỉ ẩn bớt một cột trên biểu đồ, hình nhìn gọn hơn nhưng doanh thu lại bị thiếu.

## Semantic model là gì?

**Semantic model** là lớp trung gian chứa các bảng, relationship và measure. Bản thân report không giữ dữ liệu, nó chỉ gửi truy vấn tới model.

![Semantic model của UrbanCart: fact_orders ở giữa, bốn dimension xung quanh](/pbi/model.webp)

Cách tổ chức này có lợi rõ nhất khi số báo cáo tăng lên. Một measure `Revenue` dùng được cho nhiều trang và nhiều báo cáo. Khi Finance đổi định nghĩa, bạn sửa một công thức thay vì dò từng biểu đồ. Đồng nghiệp tự làm báo cáo mới cũng ra cùng con số với bạn.

## Làm quen với Power BI Desktop

![Power BI Desktop với năm khu vực được đánh số](/pbi/report-numbered.webp)

| Số | Khu vực | Dùng khi |
|---|---|---|
| 1 | Thanh chuyển view | Chuyển giữa Report, Table, Model và DAX query view |
| 2 | Các pane bên phải | Mở pane Data, Build, Format |
| 3 | Pane Build | Chọn loại visual, gán trường vào trục và giá trị |
| 4 | Pane Filters | Lọc theo visual, theo trang hoặc toàn báo cáo |
| 5 | Nhóm Insert | Thêm visual, text box |

Trên tab Home có bốn lệnh bạn sẽ dùng trong mọi dự án. **Get data** thêm một nguồn mới. **Transform data** mở Power Query Editor để chuẩn hóa dữ liệu. **Refresh** đọc lại nguồn, chạy lại toàn bộ các bước trong Power Query rồi cập nhật model. **Publish** đưa semantic model và báo cáo lên Power BI Service.

![Menu Get data với các connector thường dùng](/pbi/get-data.webp)

Khi bấm Get data, bạn chọn connector theo định dạng của nguồn. File `.csv` dùng *Text/CSV*, file `.xlsx` dùng *Excel workbook*, còn dữ liệu nằm trong database thì dùng connector của chính database đó, ví dụ *SQL Server*.

## Chọn storage mode

**Storage mode** quyết định dữ liệu được nạp vào model hay vẫn nằm ở nguồn. Với file CSV và Excel, Power BI luôn nạp dữ liệu vào model. Với database như SQL Server, bạn được chọn khi kết nối. Có ba mode thường gặp:

| Mode | Cách hoạt động | Phù hợp | Đánh đổi |
|---|---|---|---|
| Import | Nén dữ liệu vào bộ nhớ (engine VertiPaq) | Đa số báo cáo quản trị | Dữ liệu mới bằng lần refresh gần nhất |
| DirectQuery | Gửi truy vấn về nguồn mỗi lần tương tác | Dữ liệu rất lớn hoặc cần gần thời gian thực | Tốc độ phụ thuộc nguồn, một số tính năng bị giới hạn |
| Composite | Kết hợp hai mode trên | Fact lớn đi cùng dimension nhỏ | Model phức tạp hơn |

UrbanCart có vài nghìn đơn mỗi năm và chỉ xem báo cáo vào buổi sáng, nên Import là lựa chọn hợp lý. Bạn nên bắt đầu với Import trong đa số dự án và chỉ đổi khi có lý do rõ ràng.

## Chốt định nghĩa metric trước khi vẽ biểu đồ

Trước khi mở Power BI, bạn nên ngồi với các bên liên quan để thống nhất định nghĩa. Với UrbanCart, phần cốt lõi gồm bốn metric:

| Metric | Định nghĩa | Phạm vi |
|---|---|---|
| Total Revenue | Tổng `sales_amount` | Mọi trạng thái đơn |
| Revenue | Tổng `sales_amount` | Chỉ đơn Completed |
| AOV | Revenue / số đơn | Tử số và mẫu số cùng tập đơn |
| Cancellation Rate | Đơn Cancelled / mọi đơn | Theo ngày đặt hàng |

Cột "Phạm vi" nhìn đơn giản nhưng ngăn được rất nhiều tranh cãi. Giả sử trong 100 đơn có 80 đơn hoàn tất, 12 đơn hủy và 8 đơn trả lại. Lấy đơn hủy chia cho đơn hoàn tất, tỷ lệ là 12 / 80 = 15%. Lấy đơn hủy chia cho mọi đơn, tỷ lệ là 12 / 100 = 12%. Cả hai đều được gọi là "tỷ lệ hủy", nên phải ghi rõ đang dùng cách nào.

## Cách làm bài trong khóa này

Sau mỗi bài đọc có hai quiz. Mỗi câu đi kèm một hình chụp Power BI, bạn quan sát hình rồi chọn một đáp án trong A, B, C, D và xem giải thích ngay sau khi nộp.

Phần thực hành có hai dạng. Với bài Power Query, bạn chọn từng bước biến đổi trong danh sách và điền thiết lập, tên các bước giống trong *Applied steps*. Với bài DAX, bạn viết measure trong trình soạn thảo và hệ thống tính visual được mô tả trong đề. Bấm **Chạy thử** để so kết quả với hình trong đề, khi khớp thì bấm **Nộp bài**. Bạn không cần cài Power BI Desktop.

Hệ thống chấm theo kết quả nên bạn được tự do chọn cách viết. Bài nộp còn được chạy trên một bộ dữ liệu khác mà bạn không thấy, vì vậy nếu gõ cứng một con số thì sẽ không qua.

> [!TRY]
>
> Mỗi tình huống sau nên sửa ở lớp nào?
>
> 1. Doanh thu tính cả đơn hủy dù Finance đã loại ra.
> 2. Buổi trưa báo cáo vẫn hiện dữ liệu hôm qua.
> 3. CEO không tìm thấy KPI chính.
> 4. Có 30 đơn xuất hiện hai lần.

> [!ANSWER]
>
> 1. Semantic model, vì cần sửa định nghĩa trong measure.
> 2. Distribution, cụ thể là lịch refresh.
> 3. Presentation, tức là bố cục trang.
> 4. Preparation, bằng cách khử trùng lặp trong Power Query.

## Tóm lại

Số liệu lệch nhau thường bắt nguồn từ định nghĩa, nên hãy thống nhất định nghĩa trước. Khi có lỗi, lần ngược qua từng lớp để sửa đúng chỗ. Logic dùng chung nằm ở semantic model, còn report chỉ làm nhiệm vụ trình bày.
