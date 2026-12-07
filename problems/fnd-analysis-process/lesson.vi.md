# Quy trình phân tích

Phân tích tốt không phải là "mở dữ liệu ra xem có gì". Nó đi theo một quy trình bắt đầu từ một quyết định và kết thúc bằng một hành động. Bài này dùng quy trình sáu bước, làm nền cho các khóa sau, cùng bốn loại phân tích.

## 1. Sáu bước từ câu hỏi đến hành động

| Bước | Mục tiêu | Câu hỏi chính | Ví dụ: "Vì sao tỷ lệ mua lại giảm?" |
|---|---|---|---|
| **1. Ask** | Xác định vấn đề và quyết định | Ai dùng câu trả lời? Nó thay đổi quyết định nào? Đo thành công bằng gì? | Quản lý CRM cần quyết định có chạy lại voucher khách hàng thân thiết không. Chỉ số: tỷ lệ mua lại trong 30 ngày. |
| **2. Prepare** | Tìm và thu thập đúng dữ liệu | Bảng nào? Giai đoạn nào? Dữ liệu có được phép dùng không? | Bảng đơn hàng, khách hàng và voucher trong 6 tháng gần nhất. |
| **3. Process** | Làm sạch và biến đổi | Có trùng lặp? Thiếu giá trị? Đơn test? Định nghĩa đã thống nhất chưa? | Loại tài khoản test và đơn bị hủy; thống nhất một định nghĩa "mua lại". |
| **4. Analyze** | Tìm quy luật và giải thích | Cái gì thay đổi, ở đâu, từ khi nào, vì sao? | Sụt giảm bắt đầu khi voucher kết thúc và rõ nhất ở khách hàng mới. |
| **5. Share** | Truyền đạt kết quả | Thông điệp chính là gì? Biểu đồ nào chứng minh? | Một slide: tỷ lệ mua lại theo cohort, trước và sau khi dừng voucher. |
| **6. Act** | Biến kết quả thành quyết định và đo lại | Làm gì, ai phụ trách, làm sao biết đã hiệu quả? | Chạy lại voucher nhỏ hơn chỉ cho khách mới, A/B test trong 4 tuần. |

![Quy trình phân tích sáu bước](/lessons/fnd-analysis-process/six-steps.svg)

Quy trình là một vòng lặp, không phải đường thẳng: ở bước 4 bạn thường phát hiện lỗi dữ liệu và quay lại bước 3, hoặc nhận ra câu hỏi ở bước 1 chưa đúng.

> Phần lớn các phân tích thất bại là thất bại ở bước 1. Câu hỏi mơ hồ ("Xem dữ liệu bán hàng giúp anh") thì câu trả lời cũng sẽ mơ hồ.

## 2. Bốn loại phân tích

| Loại | Câu hỏi | Ví dụ | Phương pháp thường dùng |
|---|---|---|---|
| **Descriptive (mô tả)** | Chuyện gì đã xảy ra? | Doanh thu tháng trước 3,1 tỷ đồng, giảm 8% | Tổng, trung bình, xu hướng, dashboard |
| **Diagnostic (chẩn đoán)** | Vì sao nó xảy ra? | Sụt giảm đến từ một khu vực sau khi đối thủ mở cửa hàng | Chia nhỏ, drill-down, so sánh, phân tích nguyên nhân gốc |
| **Predictive (dự báo)** | Chuyện gì có khả năng xảy ra? | Doanh thu tháng sau khoảng 2,9 tỷ đồng | Dự báo, hồi quy, machine learning |
| **Prescriptive (đề xuất)** | Nên làm gì? | Mở rộng vùng giao hàng ở khu vực đó; dự kiến tăng 200 triệu đồng | Tối ưu hóa, mô phỏng, thử nghiệm, đề xuất |

![Bốn loại phân tích](/lessons/fnd-analysis-process/analytics-types.svg)

Mỗi loại xây trên loại trước: bạn không thể giải thích một đợt sụt giảm khi chưa đo nó cho đúng. Phần lớn công việc của Data Analyst là mô tả và chẩn đoán, kết thúc bằng một đề xuất rõ ràng.

## 3. Nhận ra loại phân tích từ câu hỏi

- "Tuần trước có bao nhiêu người đăng ký?" → descriptive.
- "Vì sao lượt đăng ký giảm sau bản cập nhật app?" → diagnostic.
- "Dịp Tết dự kiến có bao nhiêu lượt đăng ký?" → predictive.
- "Quý sau nên dồn ngân sách marketing cho kênh nào?" → prescriptive.

## Ghi nhớ

- Ask → Prepare → Process → Analyze → Share → Act, và quay lại khi cần.
- Bước 1 quyết định chất lượng của mọi bước sau: xác định quyết định và chỉ số trước.
- Descriptive (cái gì), diagnostic (vì sao), predictive (sắp tới thế nào), prescriptive (nên làm gì).
