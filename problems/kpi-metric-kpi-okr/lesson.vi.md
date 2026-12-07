# Metric, KPI & OKR

Dashboard nào cũng là một danh sách con số, nhưng rất ít con số trong đó đáng được đưa vào cuộc họp ban điều hành. Trước khi tính toán bất cứ thứ gì, analyst cần một bộ từ vựng chính xác: metric là gì, khi nào nó trở thành KPI, và OKR dùng KPI như thế nào để tạo ra thay đổi. Chủ đề này xây dựng bộ từ vựng đó cùng những thói quen đi kèm.

## 1. Ba thuật ngữ hay bị dùng lẫn

| Thuật ngữ | Định nghĩa | Điều kiện để đúng là nó | Ví dụ (ví điện tử) |
|---|---|---|---|
| **Metric** | Bất kỳ đại lượng nào đo được một cách nhất quán | Có công thức và nguồn dữ liệu | Số lần mở app mỗi ngày, thời gian phiên trung bình, số thẻ ngân hàng đã liên kết |
| **KPI** (Key Performance Indicator) | Metric được chọn để theo dõi một mục tiêu kinh doanh **trọng yếu** | Gắn với mục tiêu **+ có owner + có target + có chu kỳ review** | Payment success rate tháng ≥ 98,5%, do team Payments phụ trách, review hằng tuần |
| **OKR** (Objectives and Key Results) | Phương pháp đặt mục tiêu cho một giai đoạn cố định (thường là một quý) | 1 **Objective** định tính + 2-4 **Key Result** đo được, có hạn chót | Xem bên dưới |

![Metric, KPI và OKR](/lessons/kpi-metric-kpi-okr/metric-kpi-okr.svg)

**Mọi KPI đều là metric, nhưng chỉ một số ít metric là KPI.** Một công ty có thể theo dõi hàng trăm metric nhưng chỉ vận hành bằng 10-15 KPI.

### Một OKR viết đúng cách

> **Objective:** Nâng độ ổn định của luồng thanh toán để người dùng không phải thanh toán lại.
> - **KR1:** Tăng payment success rate từ 98,0% lên 99,0% trước 31/12.
> - **KR2:** Giảm 30% số ticket CS về lỗi thanh toán so với Q3.
> - **KR3:** Giữ thời gian xử lý giao dịch p95 dưới 3 giây ở mọi tuần trong quý.

Objective nói **đích đến** bằng lời dễ nhớ. Key result nói **làm sao biết đã tới đích**: mỗi KR có metric, baseline, target và hạn chót.

### KPI khác key result thế nào

| | KPI | Key result |
|---|---|---|
| Mục đích | Theo dõi sức khỏe kinh doanh liên tục | Tạo ra một **thay đổi** cụ thể trong một giai đoạn |
| Vòng đời | Tồn tại chừng nào mô hình kinh doanh còn | Kết thúc cùng quý |
| Cách viết điển hình | "Success rate ≥ 98,5%" | "Success rate từ 98,0% lên 99,0% trước 31/12" |

Một KPI tụt dưới ngưỡng thường trở thành key result của quý sau.

### Key result khác initiative thế nào

Key result đo **kết quả (outcome)**; initiative là **công việc** để đạt kết quả đó. "Ra mắt tính năng tự động thử lại khi thanh toán thẻ lỗi" là initiative. "Success rate từ 98,0% lên 99,0%" là key result mà initiative đó nhắm tới. Nếu một KR có thể đánh dấu "xong" mà không con số nào thay đổi, đó là initiative đội lốt KR.

## 2. Cấu tạo của một KPI

Một con số chỉ trở thành KPI khi đã ghi rõ đủ các trường sau:

| Trường | Ví dụ |
|---|---|
| Tên | Payment success rate |
| Ý nghĩa kinh doanh | Tỷ lệ yêu cầu thanh toán hoàn tất không lỗi |
| Công thức | Số yêu cầu thanh toán thành công / tổng số yêu cầu thanh toán (các lần thử lại của cùng một yêu cầu chỉ tính một lần) |
| Grain và khoảng thời gian | Theo ngày; báo cáo theo tháng |
| Owner | Trưởng bộ phận Payments |
| Target và ngưỡng | ≥ 98,5% (xanh), 97,5-98,5% (vàng), < 97,5% (đỏ) |
| Chu kỳ review | Cảnh báo hằng ngày, review hằng tuần |
| Nguồn dữ liệu | Bảng `payments`, trường status |

Không có owner thì khi số chuyển đỏ sẽ không ai hành động. Không có target thì không ai biết 97,9% là tốt hay xấu.

## 3. Thế nào là một metric tốt

1. **Dễ hiểu**: ai trong phòng họp cũng giải thích được bằng một câu.
2. **So sánh được**: theo thời gian, giữa các nhóm và với target. Tỷ lệ (conversion 3,2%) so sánh tốt hơn số đếm (320 đơn), vì số đếm tăng theo traffic.
3. **Hành động được**: khi nó thay đổi, có người biết cần điều tra hoặc thay đổi gì.
4. **Đủ nhạy nhưng không nhiễu**: phản ứng với thay đổi thật trong chu kỳ review, không nhảy lung tung mỗi ngày.
5. **Khó "làm đẹp"**: muốn số tốt lên thì kinh doanh phải tốt lên thật.

> **Định luật Goodhart:** *khi một thước đo trở thành mục tiêu, nó không còn là thước đo tốt.* Nếu nhân viên tổng đài bị đánh giá theo thời lượng cuộc gọi trung bình, họ sẽ cúp máy sớm và khách phải gọi lại. Mỗi target nên đi kèm một metric có thể phát hiện việc "làm đẹp số" (xem guardrail metric ở chủ đề sau).

## 4. Mục tiêu SMART

Mục tiêu dựa trên metric nên đạt chuẩn **SMART**:

| Chữ | Ý nghĩa | Câu hỏi kiểm tra |
|---|---|---|
| S | Specific (cụ thể) | Đã rõ *cái gì* thay đổi và cho *ai* chưa? |
| M | Measurable (đo được) | Có metric và con số chưa? |
| A | Achievable (khả thi) | Target có thực tế so với baseline và nguồn lực không? |
| R | Relevant (liên quan) | Có phục vụ ưu tiên của công ty không? |
| T | Time-bound (có thời hạn) | Có hạn chót chưa? |

| Mục tiêu yếu | Vấn đề | Viết lại theo SMART |
|---|---|---|
| Cải thiện app | Thiếu S, M, T | Tăng retention D7 của người dùng mới từ 22% lên 26% trước 30/9 |
| Tăng doanh thu thật nhiều | Thiếu M, T | Tăng GMV tháng từ 40 tỷ lên 46 tỷ đồng trong Q4 |
| Đạt success rate 100% | Thiếu A | Tăng success rate từ 98,0% lên 99,0% trong quý này |

## 5. Chỉ số leading và lagging

- Chỉ số **lagging** phản ánh kết quả sau khi đã xảy ra: doanh thu, churn, NPS quý. Đây là thứ ban lãnh đạo quan tâm nhất, nhưng khi chúng biến động thì thường đã quá muộn để phản ứng.
- Chỉ số **leading** biến động sớm hơn và dự báo chỉ số lagging: số lượt đăng ký dùng thử, activation rate, tỷ lệ thêm vào giỏ, số lead đủ điều kiện. Chúng dễ hành động hơn.

![Chỉ số leading và lagging](/lessons/kpi-metric-kpi-okr/leading-lagging.svg)

Chúng tạo thành một chuỗi: **lead đủ điều kiện (leading) → dùng thử → chuyển đổi trả phí → doanh thu (lagging)**. Dashboard tốt ghép mỗi KPI lagging với một hai chỉ số leading, để thấy được sự sụt giảm vài tuần trước khi nó chạm tới doanh thu.

Leading hay lagging là khái niệm **tương đối**: conversion là leading đối với doanh thu nhưng lại là lagging đối với một thử nghiệm landing page.

## 6. Input metric và output metric

- **Output metric** là kết quả mà team không tác động trực tiếp được: doanh thu, thị phần.
- **Input metric** là đòn bẩy team kiểm soát được: số merchant được onboard, thời gian tải trang, tỷ lệ đơn giao đúng hẹn.

Team nên chịu trách nhiệm về input metric mình kiểm soát, và theo dõi output metric để xác nhận các input đó thực sự có tác dụng.

## 7. Vanity metric và actionable metric

**Vanity metric** trông ấn tượng nhưng hiếm khi làm thay đổi quyết định: tổng số người đăng ký từ ngày ra mắt, tổng lượt tải, lượt xem trang. Chúng thường là số **cộng dồn**, nên chỉ có tăng.

**Actionable metric** gắn với hành vi, được chuẩn hóa theo thời gian hoặc theo người dùng, và có thể giảm: weekly active users, % người dùng mới hoàn thành giao dịch đầu tiên trong 7 ngày, doanh thu trên mỗi người dùng hoạt động.

Phép thử: *"Nếu con số này tăng gấp đôi vào ngày mai, chúng ta có làm gì khác đi không?"* Nếu không, nhiều khả năng đó là vanity metric.

## 8. Sai lầm thường gặp

- Gọi mọi metric là KPI, khiến dashboard có 40 con số "trọng yếu" và không có trọng tâm.
- KPI không có owner hoặc target ("có theo dõi nhưng không ai hành động").
- Key result là đầu việc ("ra mắt tính năng X") thay vì kết quả.
- Chọn metric có thể tăng trong khi kinh doanh xấu đi (Goodhart).
- Chỉ báo cáo chỉ số lagging nên phát hiện vấn đề muộn cả tháng.

## Ghi nhớ

- Metric ⊃ KPI. KPI = metric + mục tiêu trọng yếu + owner + target + chu kỳ review.
- OKR = objective định tính + 2-4 key result đo được, có thời hạn; key result đo kết quả, không phải đầu việc.
- Metric tốt thì dễ hiểu, so sánh được, hành động được và khó làm đẹp; viết mục tiêu theo SMART.
- Ghép KPI lagging với chỉ số leading; giao cho team các input metric họ kiểm soát được.
- Loại vanity metric khỏi dashboard dùng để ra quyết định.
