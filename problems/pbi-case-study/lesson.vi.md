# Triển khai, quản trị & capstone

Báo cáo đã xong trên máy bạn. Sáng hôm sau đồng nghiệp mở file, bấm Refresh và nhận lỗi, vì đường dẫn nguồn chỉ tồn tại trên máy của bạn. Báo cáo chỉ thật sự có ích khi người khác dùng được mà không cần bạn ngồi cạnh.

![Refresh thất bại vì đường dẫn cục bộ](/pbi/pq-error.webp)

Bài cuối này đi từ lúc báo cáo rời máy bạn đến lúc nó giúp ra quyết định. Bạn sẽ học cách phát hành, giữ dữ liệu luôn mới, phân quyền xem, kiểm thử trước khi giao, và viết phần tóm tắt cho ban điều hành.

## Từ Desktop lên Service

Khi bấm *Publish*, cả semantic model và report được đưa lên một workspace của Power BI Service.

| Thành phần | Vai trò |
|---|---|
| Workspace | Nơi đội phát triển cộng tác, phân vai trò Admin, Member, Contributor, Viewer |
| App | Bản đóng gói dành cho người đọc cuối |
| Gateway | Cầu nối để Service refresh dữ liệu nằm trong mạng nội bộ |

Những đội có quy trình chặt thường tách ba môi trường Dev, Test và Prod, để thay đổi chưa kiểm thử không tới tay CEO. Một số tính năng còn tùy vào license của tổ chức.

## Giữ cho refresh ổn định

Phần lớn lỗi refresh đến từ đường dẫn. Giả sử file của bạn có bảy query, query nào cũng ghi `C:\Users\an\Desktop\orders.xlsx`. Trên server không có thư mục này nên cả bảy đều lỗi. Bạn tạo một **parameter** tên `SourceFolder` rồi dùng chung cho cả bảy query. Khi chuyển nguồn sang SharePoint, bạn chỉ đổi một giá trị, và môi trường test hay production cũng dùng chung được một file.

Ngoài ra, bạn nên đặt nguồn ở nơi dùng chung thay vì máy cá nhân, lên lịch refresh trước giờ mọi người xem báo cáo, và bật thông báo khi refresh thất bại. Khi bảng fact lớn dần, incremental refresh giúp chỉ nạp phần dữ liệu mới. Trên trang báo cáo, hãy ghi thời điểm cập nhật gần nhất để người đọc biết số liệu mới đến đâu.

## Ai được xem dữ liệu nào?

**Row-level security** (RLS) giới hạn số dòng theo vai trò. Ví dụ vai trò Miền Nam có bộ lọc `dim_customer[region] = "South"`, và bộ lọc này tự lan sang bảng đơn hàng qua relationship.

Có hai điều cần nhớ khi dùng RLS. Nó chỉ áp dụng cho người có quyền Viewer, còn ai được sửa workspace thì vẫn thấy mọi dòng. Và việc ẩn một visual hay một trang không bảo vệ được dữ liệu, vì người dùng vẫn có thể truy cập bằng cách khác.

Bạn cũng nên lưu một từ điển metric gồm tên, công thức, phạm vi và người chịu trách nhiệm, để sau này ai cũng tra cứu được.

## Kiểm thử trước khi phát hành

Bốn card dưới đây trông hoàn toàn bình thường, nhưng có một card tính sai.

![Average Order Value 919.804 trong khi trang nói về đơn hoàn tất](/pbi/aov.webp)

Card AOV ghi 919.804, là kết quả của 1.527.793.850 chia cho 1.661. Tử số là doanh thu của đơn hoàn tất, nhưng mẫu số lại là mọi đơn. Chia đúng cho 1.450 đơn hoàn tất thì ra 1.053.651. Power BI không báo lỗi gì ở đây, chỉ có kiểm thử mới phát hiện được.

| Hạng mục | Cách kiểm tra |
|---|---|
| Reconciliation | So tổng với hệ thống nguồn |
| Nhất quán | Tử số và mẫu số cùng phạm vi |
| Tổng con | Các thành phần cộng lại bằng tổng |
| Bộ lọc | Thử tổ hợp slicer, kể cả trường hợp không có dữ liệu |
| Phân quyền | Dùng *View as* cho từng vai trò |

Phần kiểm thử này không mất nhiều thời gian. Bạn lấy một con số từ hệ thống nguồn, chẳng hạn 1.450 đơn hoàn tất, rồi so với card khi chưa chọn slicer nào. Tiếp theo, cộng các thanh của biểu đồ thành phố xem có ra đúng 1.450 không. Sau đó chọn năm 2025 và một thành phố rồi so với bộ lọc tương ứng ở nguồn. Cuối cùng, chọn một tổ hợp không có dữ liệu: card nên để trống hoặc hiện 0, đừng báo lỗi. Tất cả mất khoảng mười phút.

## Capstone: Sales Overview 2025

CEO cần một trang báo cáo để chuẩn bị ngân sách 2026. Bạn sẽ dựng phần tính toán qua ba bài tập của chủ đề này.

![Trang Sales Overview hoàn chỉnh](/pbi/dashboard.webp)

| Tầng | Câu hỏi | Bài tập |
|---|---|---|
| KPI | Năm 2025 kết quả ra sao? | Bộ KPI cho executive summary |
| Trend | Tăng trưởng đến từ tháng nào? | Xu hướng doanh thu và YoY |
| Breakdown | Thị trường nào đóng góp chính? | Đóng góp doanh thu theo thành phố |

## Viết tóm tắt cho ban điều hành

![Doanh thu và tăng trưởng theo tháng](/pbi/visual-130.webp)

Phần tóm tắt nên mở đầu bằng kết luận, tiếp theo là bằng chứng, và kết thúc bằng hành động. Ví dụ:

> Doanh thu 2025 tăng 9,0%, đạt 1,53 tỷ đồng, nhưng mùa cao điểm chững lại. Tháng 5 (tăng 51,4%) và tháng 10 (tăng 41,7%) kéo tăng trưởng, trong khi tháng 11 giảm 4,8% và tháng 12 giảm 8,7%. Hà Nội và TP. Hồ Chí Minh đóng góp 54,4% doanh thu. Đề xuất rà soát kế hoạch khuyến mãi quý 4 trước khi tăng ngân sách 2026.

Khi viết, bạn cần tách điều dữ liệu cho thấy với điều mình suy đoán. Dữ liệu này cho biết tháng 11 giảm, nhưng chưa cho biết vì sao. Nguyên nhân nên được ghi là giả thuyết cần kiểm chứng.

> [!TRY]
>
> Viết lại phần tóm tắt này cho tốt hơn: "Năm 2025 có 1.661 đơn. Tháng 5 tốt. Một số thành phố bán nhiều hơn. Chúng ta nên làm marketing nhiều hơn."

> [!ANSWER]
>
> Đoạn trên chưa mở đầu bằng kết luận, không có con số để so sánh, và đề xuất không xuất phát từ dữ liệu. Bạn có thể viết lại như sau:
>
> "Doanh thu 2025 tăng 9,0% nhưng mùa cao điểm chững lại: tháng 11 giảm 4,8%, tháng 12 giảm 8,7%. Hà Nội và TP. Hồ Chí Minh đóng góp 54,4% doanh thu. Đề xuất rà soát kế hoạch khuyến mãi quý 4 ở hai thành phố này trước khi duyệt ngân sách 2026. Nguyên nhân chững lại vẫn cần kiểm chứng."

## Tóm lại

Nguồn dùng chung, parameter và lịch refresh giúp báo cáo chạy tốt sau khi bàn giao. Muốn bảo vệ dữ liệu thì dùng RLS, đừng trông vào việc ẩn visual. Dành mười phút kiểm thử tính nhất quán trước khi phát hành, và kết thúc báo cáo bằng một khuyến nghị có bằng chứng.
