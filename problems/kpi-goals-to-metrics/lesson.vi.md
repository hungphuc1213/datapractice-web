# Từ mục tiêu đến metric

Phần lớn metric tồi xuất phát từ việc bỏ qua một bước: ai đó hỏi "em kéo giúp anh số liệu thanh toán nhé", analyst kéo một tá biểu đồ, và cuối cùng không ai ra quyết định gì. Analyst giỏi bắt đầu từ **quyết định**, chuyển nó thành **câu hỏi**, rồi mới chọn metric và dữ liệu. Chủ đề này cho bạn một quy trình lặp lại được để đi từ một mục tiêu mơ hồ đến 3-5 KPI được định nghĩa rõ ràng.

## 1. Bắt đầu từ quyết định, không phải từ dữ liệu

Trước khi mở database, hãy ghi ra ba điều:

| Mục | Câu hỏi | Ví dụ |
|---|---|---|
| Stakeholder | Ai sẽ dùng câu trả lời? | Trưởng bộ phận Payments |
| Quyết định | Họ sẽ quyết định gì dựa trên nó? | Ưu tiên sửa lỗi thanh toán nào trong sprint tới |
| Hạn chót | Khi nào cần? | Buổi sprint planning sáng thứ Hai |

Nếu không gọi được tên quyết định, yêu cầu đó chưa sẵn sàng để làm. Hãy hỏi lại: *"Tùy vào kết quả, anh/chị sẽ làm gì khác đi?"*

### Làm rõ câu hỏi bằng 5W1H

| | Mơ hồ | Đã làm rõ |
|---|---|---|
| What | "Xem tình hình thanh toán" | Tỷ lệ thanh toán thẻ thất bại |
| Who | | Người dùng Android, app phiên bản 5.x |
| When | | 14 ngày gần nhất so với 14 ngày trước đó |
| Where | | Màn hình checkout, theo từng ngân hàng |
| Why | | Tỷ lệ thất bại tăng từ 1,8% lên 2,6% |
| How | | Chia theo mã lỗi và ngân hàng, xếp hạng theo số giao dịch thất bại |

Kết quả: *"Vì sao tỷ lệ thanh toán thẻ thất bại trên Android tăng từ 1,8% lên 2,6% trong 14 ngày qua, và mã lỗi, ngân hàng nào chiếm phần lớn mức tăng?"*

## 2. Goal → Question → Metric (GQM)

GQM là cách kinh điển để nối mục tiêu với metric:

![Goal → question → metric](/lessons/kpi-goals-to-metrics/goal-question-metric.svg)

1. **Goal**: điều doanh nghiệp muốn đạt được. *Thanh toán nhanh gọn, không trục trặc.*
2. **Questions**: những gì cần biết để đánh giá tiến độ. *Giao dịch có thành công không? Có nhanh không? Người dùng có phải thử lại không?*
3. **Metrics**: các con số trả lời từng câu hỏi. *Success rate; thời gian thanh toán trung vị; số lần thử lại trên mỗi giao dịch hoàn tất.*

Sau đó thêm hai bước để metric dùng được trong thực tế:

4. **Data**: mỗi metric lấy từ đâu và ở grain nào (log thanh toán, mỗi dòng là một lần thử; event của app, mỗi dòng là một lần xem màn hình).
5. **Evaluation**: đánh giá con số bằng cách nào (so với target, kỳ trước, benchmark, so sánh giữa các nhóm).

## 3. Viết objective theo mẫu "[hành động] thể hiện qua [metric]"

Mẫu gọn để viết mục tiêu đo được:

> *Giúp thanh toán nhanh gọn*, **thể hiện qua** *payment success rate tối thiểu 98,5% và thời gian thanh toán trung vị dưới 20 giây vào cuối Q3.*

Nếu không hoàn thành được câu này bằng một metric và một con số, mục tiêu đó chưa đo được.

## 4. Bảy bước từ mục tiêu đến KPI

1. **Làm rõ mục tiêu kinh doanh và owner.** Một mục tiêu, một người chịu trách nhiệm.
2. **Liệt kê hành vi người dùng** cho thấy mục tiêu đã đạt. "Người dùng thanh toán không cần thử lại", "người dùng thanh toán bằng phương thức mới".
3. **Brainstorm metric ứng viên** cho từng hành vi. Cứ liệt kê thoải mái: 10-15 ứng viên là bình thường.
4. **Chọn ra 3-5 metric** theo tiêu chí ở mục 5.
5. **Định nghĩa chính xác từng metric**: tử số, mẫu số, grain, khoảng thời gian, bộ lọc (học ở các chủ đề sau).
6. **Kiểm tra dữ liệu**: có tồn tại không, có đầy đủ không, có đủ tin cậy không? Metric không tính được chỉ là mong muốn.
7. **Đặt target và nhịp review**: baseline, target, ngưỡng cảnh báo, owner, tần suất.

![Bảy bước từ mục tiêu đến KPI](/lessons/kpi-goals-to-metrics/seven-steps.svg)

## 5. Chọn 3-5 metric từ nhiều ứng viên

Chấm điểm các ứng viên theo các tiêu chí sau rồi giữ lại những metric tốt nhất:

| Tiêu chí | Câu hỏi |
|---|---|
| Liên quan | Nó có thay đổi khi mục tiêu đạt (hoặc không đạt) không? |
| Bao phủ | Các metric được chọn có cùng bao phủ khối lượng, chất lượng và tốc độ không? |
| Hành động được | Khi nó biến động, có người biết phải làm gì không? |
| Có dữ liệu | Hôm nay có tính được một cách tin cậy không? |
| Độc lập | Nó có thêm thông tin mới, hay luôn biến động cùng một metric khác? |

Loại bỏ metric trùng lặp (hai metric luôn tương quan 95%), số đếm kiểu vanity và metric không ai sở hữu.

## 6. Metric tree

Metric tree chia một mục tiêu thành các thành phần cho tới khi mỗi nhánh lá đều đo được và giao được cho người phụ trách.

```
Mục tiêu: thanh toán dễ dàng hơn
├── Độ tin cậy: success rate
│   ├── theo phương thức (thẻ, tài khoản ngân hàng, số dư ví)
│   └── theo thiết bị / phiên bản app
├── Tốc độ: thời gian thanh toán trung vị
└── Công sức: số lần thử lại / giao dịch hoàn tất, số bước ở checkout
```

Với KPI là tích của các thành phần, cây có thể ở dạng **nhân**:

```
Doanh thu = Số phiên × Conversion rate × AOV
            │          │                 └── số sản phẩm mỗi đơn × giá mỗi sản phẩm
            │          └── theo thiết bị, theo nguồn traffic
            └── theo kênh (organic, paid, referral)
```

Cây cho thấy thay đổi có thể đến từ đâu và team nào sở hữu nhánh nào. Bạn sẽ dùng lại chính cây này để giải thích vì sao KPI biến động.

## 7. Sai lầm thường gặp

- Bắt đầu từ dữ liệu dễ kéo thay vì từ quyết định cần đưa ra.
- Theo dõi 15 metric cho một mục tiêu: không metric nào được chú ý.
- Metric đo hoạt động ("số chiến dịch đã chạy") thay vì kết quả.
- Bỏ qua bước 6 và tới buổi review mới phát hiện không có dữ liệu.

## Ghi nhớ

- Bắt đầu từ stakeholder, quyết định và hạn chót; làm rõ câu hỏi bằng 5W1H.
- Goal → Questions → Metrics → Data → Evaluation.
- Viết objective theo mẫu "[hành động] thể hiện qua [metric + con số + hạn chót]".
- Làm theo bảy bước; giữ 3-5 metric liên quan, hành động được, có dữ liệu và độc lập với nhau.
- Dùng metric tree để thấy rõ chỗ thiếu, chỗ trùng và người phụ trách.
