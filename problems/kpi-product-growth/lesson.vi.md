# Product & growth metrics

KPI tài chính cho biết chuyện gì đã xảy ra với dòng tiền; product metric cho biết **vì sao**. Chúng theo dõi người dùng trên toàn bộ hành trình: họ có đến không, có trải nghiệm được giá trị không, có quay lại không, có trả tiền không, có rủ thêm người khác không? Chủ đề này trình bày framework phễu, activation, retention theo cohort, mức độ gắn kết và growth accounting: bộ công cụ mà product analyst dùng hằng ngày.

## 1. AARRR: hành trình người dùng

| Giai đoạn | Câu hỏi | Metric ví dụ |
|---|---|---|
| **Acquisition** | Đúng người có tìm đến không? | Lượt cài và đăng ký theo kênh, CAC |
| **Activation** | Họ có nhanh chóng trải nghiệm giá trị cốt lõi không? | % người dùng mới hoàn thành bài học đầu tiên trong 3 ngày |
| **Retention** | Họ có quay lại không? | Retention D1 / D7 / D30, WAU |
| **Revenue** | Họ có trả tiền không? | Tỷ lệ chuyển từ dùng thử sang trả phí, ARPU, LTV |
| **Referral** | Họ có giới thiệu người khác không? | Số lời mời gửi đi mỗi người dùng, số đăng ký qua giới thiệu |

![Phễu AARRR](/lessons/kpi-product-growth/aarrr.svg)

Hãy đọc nó như một phễu: mỗi giai đoạn có tỷ lệ chuyển đổi từ giai đoạn trước. Điểm rơi lớn nhất thường là nơi đáng đầu tư nhất. Retention nằm ở giữa là có lý do: thiếu retention, chi tiêu cho acquisition giống như đổ nước vào thùng thủng.

## 2. Activation: "aha moment"

**Activation** = người dùng mới thực hiện hành động then chốt dự báo việc sử dụng lâu dài, trong một khoảng thời gian nhất định.

| Sản phẩm | Sự kiện activation (ví dụ) | Khoảng thời gian |
|---|---|---|
| Ví điện tử | Giao dịch thành công đầu tiên sau khi liên kết ngân hàng | 7 ngày |
| App học ngoại ngữ | Hoàn thành bài học đầu tiên | 3 ngày |
| Mạng xã hội | Theo dõi ≥ 5 tài khoản | 7 ngày |
| B2B SaaS | Team mời ≥ 2 đồng nghiệp và tạo một dự án | 14 ngày |

Cách tìm sự kiện activation: so sánh nhóm người dùng còn hoạt động ở ngày 30 với nhóm đã rời đi, tìm những hành động sớm phân biệt rõ hai nhóm. Sau đó kiểm chứng bằng thử nghiệm: đẩy thêm người dùng thực hiện hành động đó thì retention phải tăng.

**Activation rate theo kênh thu hút** cho thấy kênh nào mang về người dùng thật, chứ không chỉ lượt cài. Một kênh rẻ nhưng activation thấp thường lại đắt hơn nếu tính trên mỗi người dùng *đã activate*.

```sql
-- Activation trong vòng 3 ngày kể từ khi đăng ký, theo kênh
SELECT u.channel,
       COUNT(*) AS signups,
       COUNT(*) FILTER (WHERE a.first_lesson_at < u.signup_at + INTERVAL '3 days') AS activated,
       ROUND(100.0 * COUNT(*) FILTER (WHERE a.first_lesson_at < u.signup_at + INTERVAL '3 days')
             / COUNT(*), 2) AS activation_pct
FROM users u
LEFT JOIN first_lessons a ON a.user_id = u.user_id
GROUP BY u.channel;
```

Chú ý `LEFT JOIN`: người dùng chưa từng hoàn thành bài học nào vẫn phải nằm trong mẫu số.

## 3. Retention và cohort

**Cohort** nhóm người dùng theo thời điểm bắt đầu (ngày cài app, tuần đăng ký, tháng mua hàng đầu tiên). So sánh giữa các cohort là so sánh tương đương: người dùng tham gia sau một thay đổi sản phẩm với người dùng tham gia trước đó.

- **Retention DN** (cách kinh điển) = % người trong cohort hoạt động **đúng** ngày thứ N sau khi tham gia: D1, D7, D30.
- **Rolling / unbounded retention** = % hoạt động vào ngày thứ N **hoặc sau đó**. Cao hơn, hữu ích cho sản phẩm dùng không thường xuyên.
- **Retention theo tuần / tháng** cho sản phẩm dùng hằng tuần (đi chợ online) hoặc hằng tháng (thanh toán hóa đơn).

Một bảng cohort retention:

| Cohort (tuần cài app) | Số người dùng | D1 | D7 | D30 |
|---|---|---|---|---|
| 2026-W14 | 4.200 | 41% | 22% | 13% |
| 2026-W15 | 3.900 | 43% | 24% | 14% |
| 2026-W16 | 4.500 | 47% | 27% | (chưa có) |

Đọc theo cột để xem cohort mới có giữ chân tốt hơn không; đọc theo hàng để thấy đường suy giảm. Đường cong **đi ngang** (D30 ≈ D60) nghĩa là đã có một nhóm người dùng cốt lõi ở lại; đường cong tiếp tục rơi về 0 nghĩa là sản phẩm chưa đạt product-market fit.

Cohort còn quá mới chưa có dữ liệu D30: để ô **trống**, không bao giờ ghi 0%.

## 4. Mức độ gắn kết: DAU, WAU, MAU và stickiness

- **DAU / WAU / MAU** = số người dùng phân biệt hoạt động trong một ngày / một tuần / một tháng. Luôn đếm **người dùng phân biệt (distinct)**, không bao giờ đếm sự kiện.
- **Stickiness = DAU trung bình / MAU.** 20% nghĩa là người dùng tháng trung bình hoạt động khoảng 6 ngày mỗi tháng. App nhắn tin đạt trên 50%; app du lịch tự nhiên sẽ thấp.
- Định nghĩa "hoạt động" cẩn thận (chủ đề trước): mở app là tín hiệu yếu hơn một giao dịch.

Stickiness phụ thuộc vào tần suất sử dụng tự nhiên của nhu cầu: hãy so với các sản phẩm tương tự, không so giữa các ngành.

## 5. Growth accounting

Báo cáo "MAU +5%" che đi những gì xảy ra bên dưới. Growth accounting chia người dùng của một tháng thành các nhóm:

![Biểu đồ thác nước growth accounting](/lessons/kpi-product-growth/growth-accounting.svg)

| Nhóm | Định nghĩa (tháng này = M) |
|---|---|
| **New** | Hoạt động trong M lần đầu tiên |
| **Retained** | Hoạt động trong cả M và M−1 |
| **Resurrected** | Hoạt động trong M, không hoạt động trong M−1, nhưng từng hoạt động ở một tháng trước đó |
| **Churned** | Hoạt động trong M−1 nhưng không hoạt động trong M |

Các đẳng thức:

> **MAU(M) = New + Retained + Resurrected**
> **MAU(M) − MAU(M−1) = New + Resurrected − Churned**

| Tháng | MAU | New | Retained | Resurrected | Churned |
|---|---|---|---|---|---|
| Tháng 5 | 100.000 | 30.000 | 62.000 | 8.000 | 35.000 |
| Tháng 6 | 105.000 | 33.000 | 64.000 | 8.000 | 36.000 |

MAU tăng 5%, nhưng 36% người dùng của tháng 5 đã rời đi. Tăng trưởng đang dựa vào 33.000 người dùng mới mỗi tháng: khi ngừng chi cho acquisition, MAU sẽ giảm. Tỷ lệ đáng xem là **quick ratio** = (New + Resurrected) / Churned = 41.000 / 36.000 ≈ 1,1; sản phẩm tiêu dùng khỏe mạnh thường trên 1,5.

## 6. Referral và độ lan truyền

- **Số lời mời mỗi người dùng** và **tỷ lệ chấp nhận lời mời**.
- **Hệ số lan truyền K** = số lời mời mỗi người dùng × tỷ lệ chấp nhận. K = 0,3 nghĩa là cứ 10 người dùng mang về thêm 3 người; K > 1 nghĩa là tăng trưởng tự duy trì (hiếm gặp).

## 7. Sai lầm thường gặp

- Đếm sự kiện thay vì người dùng phân biệt khi tính DAU / MAU.
- Ghi 0% cho các cohort còn quá mới để có số liệu.
- Chọn sự kiện activation vì dễ ghi log, không phải vì nó dự báo retention.
- Ăn mừng MAU tăng mà không nhìn churn và quick ratio.
- So sánh stickiness giữa các sản phẩm có tần suất sử dụng tự nhiên khác nhau.

## Ghi nhớ

- AARRR sắp xếp metric theo hành trình người dùng; đầu tư vào điểm rơi lớn nhất.
- Activation = hành động then chốt trong một khoảng thời gian; kiểm chứng bằng retention và so sánh theo kênh.
- Retention theo cohort (D1 / D7 / D30); đường cong đi ngang cho thấy có nhóm người dùng cốt lõi; để trống ô của cohort còn mới.
- Stickiness = DAU trung bình / MAU, đếm trên người dùng phân biệt.
- Growth accounting: MAU = New + Retained + Resurrected; theo dõi churn và quick ratio.
