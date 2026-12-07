# Nghề data

"Làm data" bao gồm nhiều công việc khác nhau. Tên chức danh cũng khác nhau giữa các công ty, nên hãy đánh giá một vị trí qua công việc hằng ngày chứ không qua cái tên. Bài này so sánh năm vai trò bạn sẽ gặp nhiều nhất.

## 1. Tổng quan năm vai trò

| Vai trò | Câu hỏi chính | Đầu ra thường gặp | Công cụ chính |
|---|---|---|---|
| **Data Analyst (DA)** | Chuyện gì đã xảy ra, vì sao, và nên làm gì? | Phân tích, báo cáo, dashboard, đề xuất | SQL, Excel / Google Sheets, BI tool, Python |
| **Business Analyst (BA)** | Doanh nghiệp cần gì, quy trình hay sản phẩm nên vận hành thế nào? | Tài liệu yêu cầu, sơ đồ quy trình, user story, spec | Tài liệu, sơ đồ, Excel, một ít SQL |
| **BI Developer** | Làm sao để mọi người có số liệu đáng tin và tự tra cứu được? | Data model, semantic layer, dashboard chạy thật | SQL, Power BI / Looker Studio / Tableau, DAX |
| **Data Engineer (DE)** | Dữ liệu đi từ hệ thống nguồn vào warehouse thế nào, đúng giờ và chính xác? | Pipeline, bảng trong warehouse, kiểm tra chất lượng dữ liệu | SQL, Python, Airflow, Spark, dịch vụ cloud |
| **Data Scientist (DS)** | Chuyện gì sẽ xảy ra, có tự động hóa được quyết định không? | Mô hình dự báo, thử nghiệm, hệ thống gợi ý | Python, thống kê, thư viện machine learning |

![Năm vai trò trong ngành dữ liệu](/lessons/fnd-data-roles/five-roles.svg)

## 2. Một ngày làm việc của từng vai trò

Cùng một vấn đề ("Tỷ lệ thanh toán thẻ thành công giảm tuần trước") sẽ đến bàn của nhiều người:

- **Data Engineer** kiểm tra log thanh toán có về đầy đủ không. Một pipeline bị lỗi có thể trông y hệt một đợt sụt giảm thật.
- **Data Analyst** chia tỷ lệ thành công theo ngân hàng, thiết bị và phiên bản app, phát hiện sụt giảm tập trung ở một ngân hàng sau bản cập nhật app, rồi đề xuất cách xử lý kèm tác động dự kiến.
- **BI Developer** thêm góc nhìn "tỷ lệ thành công theo ngân hàng" và cảnh báo vào dashboard thanh toán, để lần sau phát hiện ngay ngày đầu.
- **Business Analyst** viết yêu cầu cho team sản phẩm: cơ chế thử lại, thông báo lỗi, tiêu chí nghiệm thu.
- **Data Scientist** xây mô hình dự đoán giao dịch nào dễ thất bại để chuyển sang cổng thanh toán khác.

## 3. Những kỹ năng quan trọng

Ở mọi vai trò đều có ba nhóm kỹ năng:

1. **Kỹ thuật**: SQL (gần như vai trò nào cũng cần), bảng tính, một BI tool, Python cho analyst trở lên.
2. **Tư duy phân tích**: chia một câu hỏi mơ hồ thành các phần đo được, kiểm tra số liệu, nắm thống kê cơ bản.
3. **Hiểu kinh doanh & giao tiếp**: hiểu công ty kiếm tiền thế nào, viết rõ ràng, trình bày đề xuất.

Với Data Analyst, thứ tự học phù hợp với đa số người là: nền tảng dữ liệu → SQL → bảng tính → BI / trực quan hóa → Python → thống kê và case kinh doanh.

## 4. Lộ trình nghề nghiệp

Không có một nấc thang duy nhất, nhưng các hướng đi phổ biến là:

- **Junior DA → DA → Senior DA → Analytics Lead / Manager** (phạm vi rộng hơn, hướng dẫn người khác, phụ trách một mảng kinh doanh).
- **DA → BI Developer hoặc Analytics Engineer** (thiên về mô hình hóa và kỹ thuật).
- **DA → Data Scientist** (thiên về thống kê và machine learning).
- **DA → Product / vai trò kinh doanh** (dùng phân tích để trực tiếp ra quyết định).

## Ghi nhớ

- Đánh giá vai trò qua câu hỏi nó trả lời và đầu ra, không qua chức danh.
- DA giải thích và đề xuất; BA đặc tả yêu cầu; BI xây báo cáo tự phục vụ đáng tin cậy; DE di chuyển và chuẩn bị dữ liệu; DS dự báo và tự động hóa.
- SQL + tư duy phân tích + hiểu kinh doanh là nền tảng chung của gần như mọi nghề data.
