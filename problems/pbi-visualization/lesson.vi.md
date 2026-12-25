# Thiết kế báo cáo & tương tác

Bản nháp đầu tiên gửi CEO có đủ mọi số liệu, nhưng ba con số quan trọng nhất nằm ở cuối trang, dưới một biểu đồ tròn năm màu. CEO lướt qua rồi hỏi lại đúng những gì đã có trên trang. Dữ liệu không thiếu, chỉ là cách sắp xếp chưa giúp người đọc tìm thấy nó.

![Trang nháp: KPI bị đẩy xuống dưới cùng](/pbi/kpi-bottom.webp)

Bài này hướng dẫn bạn thiết kế một trang báo cáo bắt đầu từ quyết định của người đọc, chọn biểu đồ phù hợp, sắp xếp thông tin theo thứ tự dễ đọc, và kiểm tra slicer cùng các tương tác trước khi giao.

## Bắt đầu từ quyết định

Trước khi kéo visual đầu tiên, bạn trả lời ba câu hỏi. Với UrbanCart, câu trả lời là:

- Ai đọc? CEO, xem trong 5 phút mỗi sáng thứ Hai.
- Họ cần quyết định gì? Phân bổ ngân sách cho kênh và thành phố nào.
- Họ sẽ hỏi gì? Doanh thu có đạt kỳ vọng không, và thay đổi đến từ đâu.

Visual nào không giúp trả lời ba câu này thì chuyển sang trang chi tiết.

## Chọn biểu đồ

| Quan hệ | Visual nên dùng | Ví dụ |
|---|---|---|
| Xu hướng theo thời gian | Line chart | Doanh thu 12 tháng |
| So sánh giữa các nhóm | Bar chart đã sắp xếp | Doanh thu theo thành phố |
| Một chỉ số chính | Card | Revenue, AOV |
| Tỷ trọng, ít nhóm | Bar chart 100% hoặc bar kèm % | Tỷ trọng kênh bán |
| Tra cứu chính xác | Table, matrix | Doanh thu và YoY theo tháng |

![Cùng dữ liệu: biểu đồ tròn (A) và biểu đồ thanh (B)](/pbi/pie-bar.webp)

Mắt người so chiều dài tốt hơn nhiều so với so góc. Ở hình A, bạn khó nói chắc thành phố nào dẫn đầu. Ở hình B, câu trả lời thấy ngay, kèm cả giá trị cụ thể.

Cùng một bảng doanh thu theo thành phố và theo tháng, biểu đồ phù hợp còn tùy câu hỏi. Muốn biết thành phố nào dẫn đầu, bạn dùng bar chart đã sắp xếp. Muốn biết công ty có tăng trưởng không, bạn dùng line chart với một đường cho tổng. Còn khi cần tra Đà Nẵng tháng 3 là bao nhiêu, một matrix sẽ tiện hơn cả.

## Sắp xếp thông tin trên trang

Người đọc thường nhìn từ góc trên bên trái. Vì vậy bạn đặt KPI ở trên cùng để cho biết tình hình hiện tại, xu hướng ở giữa để thấy diễn biến so với cùng kỳ, và phần phân rã theo thành phố hay category ở dưới để giải thích thay đổi đến từ đâu.

![Bản sửa: KPI, xu hướng, rồi phân rã](/pbi/dashboard.webp)

Mỗi trang nên có khoảng 6 đến 8 visual, căn theo cùng một lưới và chừa khoảng trắng giữa các khối.

## Giúp người đọc thấy điều quan trọng

Khi số thanh ít, bạn hiện data label và bỏ gridline cho đỡ rối. Dùng một màu chủ đạo cho cả trang, và để dành một màu tương phản cho chỗ cần chú ý. Với những con số cần cảnh báo, chẳng hạn YoY âm, conditional formatting sẽ tự đổi màu theo dữ liệu. Nhớ thêm nhãn hoặc ký hiệu bên cạnh màu, vì không phải ai cũng phân biệt màu tốt.

![Đơn Large tập trung ở Electronics](/pbi/size-slicer.webp)

Tiêu đề là chỗ dễ cải thiện nhất. Thay vì mô tả biểu đồ có gì, bạn viết luôn điều người đọc nên nhận ra:

| Trước | Sau |
|---|---|
| Doanh thu theo tháng | Tháng 11 là đỉnh ở cả hai năm, nhưng năm 2025 thấp hơn 4,8% |
| Số đơn theo kênh | App mang về nhiều đơn nhất |
| YoY % | Tăng trưởng chậm lại trong hai tháng cuối |

Một cách tự kiểm tra là chỉ đọc các tiêu đề, bỏ qua biểu đồ. Nếu vẫn hiểu được câu chuyện của cả trang thì bạn đã làm tốt.

## Slicer và bộ lọc

![Hai slicer kết hợp: năm 2025 và Fashion](/pbi/slicers.webp)

Khi người đọc chọn nhiều slicer, các điều kiện được áp dụng cùng lúc. Card 353 trong hình chỉ đếm đơn Fashion của năm 2025. Ngoài slicer, pane Filters còn có bộ lọc ở ba cấp là visual, trang và toàn báo cáo. Nếu có bộ lọc mà người đọc không nhìn thấy, ví dụ đã loại đơn test, bạn nên ghi chú ngay trên trang.

## Tương tác giữa các visual

Khi bấm vào một cột, các visual khác phản ứng theo hai cách. Với **cross-filter**, chúng chỉ giữ phần liên quan. Với **cross-highlight**, phần còn lại bị làm mờ đi.

![Chọn 2025: cột 2024 mờ đi, card lọc theo](/pbi/cross-filter.webp)

Bạn vào *Format*, chọn *Edit interactions* để quyết định cho từng cặp visual. Ví dụ card doanh thu toàn công ty nên đặt là *None*, để con số không đổi khi người đọc bấm vào một vùng.

![Edit interactions: Filter, Highlight, None](/pbi/edit-interactions.webp)

## Từ mô tả đến phân tích

![Doanh thu theo tháng, 2024 và 2025](/pbi/line.webp)

Nhìn biểu đồ trên, câu "tháng 11 cao nhất năm" mới là mô tả. Người làm phân tích sẽ nhận ra tháng 11 là đỉnh ở cả hai năm, tức là có yếu tố mùa vụ, và đỉnh năm 2025 thấp hơn năm 2024 khoảng 4,8%. Từ đó mới bàn được chuyện chuẩn bị cho mùa cao điểm tới. Mỗi nhận xét của bạn nên có đủ hiện tượng, so sánh và ý nghĩa đối với quyết định.

> [!TRY]
>
> Một trang báo cáo dành cho giám đốc bán hàng có 14 visual, một biểu đồ tròn 11 thành phố, bảy màu, và tỷ lệ đạt mục tiêu nằm ở góc dưới bên phải. Bạn sẽ thay đổi bốn điều gì?

> [!ANSWER]
>
> 1. Đưa tỷ lệ đạt mục tiêu lên góc trên bên trái dưới dạng card.
> 2. Thay biểu đồ tròn bằng bar chart đã sắp xếp, ví dụ top 5 thành phố và một nhóm "Khác".
> 3. Dùng một màu chủ đạo, thêm một màu tương phản cho phần chưa đạt mục tiêu.
> 4. Giữ lại 6 đến 8 visual, phần chi tiết chuyển sang trang thứ hai.

## Tóm lại

Xác định quyết định của người đọc trước, sau đó mới chọn visual. Đặt KPI ở trên, xu hướng ở giữa, phân rã ở dưới. Dùng bar chart đã sắp xếp để so sánh và line chart để xem thời gian. Trước khi giao báo cáo, hãy thử slicer và tương tác kỹ như thử công thức.
