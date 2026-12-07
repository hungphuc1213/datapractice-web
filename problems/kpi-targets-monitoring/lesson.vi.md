# Đặt target & theo dõi KPI

KPI không có target thì không đánh giá được, và KPI không ai theo dõi thì không kích hoạt được hành động. Chủ đề cuối này biến KPI thành một hệ thống quản trị: đặt target vừa tham vọng vừa đáng tin, phân bổ target theo tháng, phát hiện vấn đề sớm bằng cảnh báo, và trình bày tất cả trên một scorecard.

## 1. Các phương pháp đặt target

| Phương pháp | Cách làm | Dùng khi | Cần lưu ý |
|---|---|---|---|
| **Theo xu hướng lịch sử** | Giá trị năm trước × (1 + tăng trưởng kỳ vọng) | Kinh doanh ổn định | Năm trước có thể có sự kiện bất thường |
| **Điều chỉnh theo mùa vụ** | Chia target năm theo tỷ trọng từng tháng của năm trước | Có tính mùa vụ rõ (Tết, 11.11, mùa tựu trường) | Ngày lễ di chuyển (Tết rơi vào tháng 1 hay tháng 2) |
| **Benchmark** | Tham chiếu từ ngành hoặc đối thủ | Có số liệu tham chiếu tương đương | Benchmark có thể dùng định nghĩa khác |
| **Bottom-up** | Xây từ năng lực và kế hoạch: số cửa hàng × doanh số mỗi cửa hàng, số nhân viên sales × số deal mỗi người | KPI phụ thuộc vào vận hành | Các kế hoạch lạc quan cộng lại thành tổng phi thực tế |
| **Top-down** | Do chiến lược hoặc nhà đầu tư đặt ra | Mục tiêu cấp công ty | Phải đối chiếu với tính khả thi từ bottom-up |

Thực tế, target là kết quả của đàm phán: tham vọng top-down gặp tính khả thi bottom-up, và khoảng cách giữa hai bên được lấp bằng các initiative cụ thể.

### Thế nào là target tốt

- **Tham vọng nhưng khả thi**: một target "với tới" mà team đạt được khoảng 60-70% số lần sẽ giữ được động lực. Target lúc nào cũng vượt là quá dễ; target không bao giờ đạt sẽ bị phớt lờ.
- **Được owner đồng thuận**: người chịu trách nhiệm phải chấp nhận nó.
- **Cố định trong kỳ**: đổi target giữa quý làm mất ý nghĩa của nó. Nếu cần, hãy dự báo lại (re-forecast) riêng.
- **Cùng phiên bản định nghĩa** với số thực tế (metric dictionary).

## 2. Target theo tháng có tính mùa vụ

Đừng chia target năm cho 12 khi doanh số có tính mùa vụ. Hãy dùng **tỷ trọng của từng tháng trong tổng doanh số năm trước**:

![Target theo tháng có tính mùa vụ](/lessons/kpi-targets-monitoring/seasonal-targets.svg)

> target(tháng) = target năm × doanh số năm trước(tháng) / tổng doanh số năm trước

**Ví dụ.** Target năm 120 tỷ đồng. Năm trước tháng 12 chiếm 15% doanh số cả năm → target tháng 12 = 120 tỷ × 0,15 = **18 tỷ**, không phải 10 tỷ.

Chỉ làm tròn ở **bước cuối**, và kiểm tra tổng target các tháng vẫn bằng target năm. Nếu ngày lễ dịch chuyển (năm nay Tết cuối tháng 1, năm trước giữa tháng 2), hãy điều chỉnh tay tỷ trọng của hai tháng đó.

## 3. Ngưỡng và quy tắc trạng thái

Scorecard cần quy tắc chuyển một con số thành trạng thái, được quyết định **trước khi** có số liệu:

| Trạng thái | Quy tắc (ví dụ cho KPI "càng cao càng tốt") |
|---|---|
| Đúng tiến độ (xanh) | thực tế ≥ 100% target |
| Có rủi ro (vàng) | 95% ≤ thực tế < 100% target |
| Chệch hướng (đỏ) | thực tế < 95% target |

Với KPI "càng thấp càng tốt" (churn, chi phí, thời gian giao hàng) thì quy tắc đảo ngược. Với KPI cộng dồn khi đang ở giữa kỳ, hãy so **thực tế lũy kế đến nay** với **target lũy kế đến nay** (phân bổ theo thời gian, tốt nhất là theo mùa vụ), không so với target của cả kỳ.

## 4. Cảnh báo: phát hiện vấn đề sớm

Giám sát là so giá trị hôm nay với giá trị **kỳ vọng** và gắn cờ khi lệch nhiều.

1. **Baseline**: ví dụ trung bình của **7 ngày trước đó**, không tính hôm nay. Nếu tính cả hôm nay, một ngày tăng vọt sẽ tự kéo baseline của chính nó lên. Cửa sổ 7 ngày còn chứa mỗi thứ trong tuần đúng một lần, giúp làm mượt biến động theo tuần. Với KPI có chu kỳ tuần rõ rệt, hãy so với cùng thứ của các tuần trước.
2. **Độ lệch** = (giá trị − baseline) / baseline.
3. **Ngưỡng**: một biên cố định (ví dụ ±20%) hoặc theo thống kê (ví dụ lệch quá 3 độ lệch chuẩn so với trung bình các ngày gần đây).
4. **Cả hai chiều**: tăng đột biến có thể là đếm trùng, gian lận hoặc lỗi tracking, không phải tin tốt.

```sql
SELECT metric, day, value,
       AVG(value) OVER (PARTITION BY metric ORDER BY day
                        ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS baseline
FROM daily_kpis;
```

`ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING` lấy đúng 7 dòng trước đó và không tính dòng hiện tại. Chỉ đánh giá những ngày có đủ 7 ngày trước đó (nếu không, baseline được tính trên ít ngày hơn).

**Alert fatigue (nhờn cảnh báo)**: quá nhiều báo động giả thì mọi người sẽ thôi đọc cảnh báo. Hãy tinh chỉnh ngưỡng trên dữ liệu lịch sử, chuyển mỗi cảnh báo tới đúng owner, và kèm đủ ngữ cảnh (nhóm bị ảnh hưởng, 7 ngày gần nhất) để hành động được mà không cần mở dashboard.

## 5. KPI scorecard

Một bảng một trang mà mọi stakeholder đọc theo cùng một cách:

![Một KPI scorecard](/lessons/kpi-targets-monitoring/scorecard.svg)

| KPI | Công thức | Target | Thực tế | Trạng thái | Tần suất | Owner |
|---|---|---|---|---|---|---|
| Payment success rate | Số yêu cầu thành công / số yêu cầu | ≥ 98,5% | 98,7% | Đúng tiến độ | Hằng ngày | Trưởng bộ phận Payments |
| GMV tháng | Tổng giá trị đơn hoàn tất | 46 tỷ | 43,1 tỷ (đạt 92% lũy kế) | Có rủi ro | Hằng tuần | Trưởng bộ phận Commerce |
| Retention D7 (người dùng mới) | Hoạt động ngày 7 / cohort | 26% | 23,5% | Chệch hướng | Hằng tuần | Trưởng bộ phận Product |

Thực hành tốt với scorecard:

- Tối đa 8-12 KPI cho mỗi nhóm người xem; chi tiết nằm ở các dashboard drill-down.
- Hiển thị xu hướng (sparkline hoặc vài kỳ gần nhất) cạnh giá trị hiện tại.
- Liên kết mỗi KPI tới mục tương ứng trong metric dictionary.
- Thêm một nhận xét ngắn cho mỗi KPI vàng hoặc đỏ: nguyên nhân và hành động.

## 6. Tần suất cập nhật và review

Chọn nhịp theo tốc độ KPI có thể thay đổi **và** tốc độ bạn có thể hành động:

| KPI | Thay đổi trong | Giám sát |
|---|---|---|
| Payment success rate, uptime của website | Vài phút | Cảnh báo thời gian thực / theo giờ |
| Số đơn, GMV, conversion | Một ngày | Cảnh báo hằng ngày, review hằng tuần |
| Retention, activation | Một tuần (cohort cần thời gian) | Hằng tuần |
| LTV / CAC, churn, NPS | Một tháng hoặc lâu hơn | Hằng tháng / hằng quý |

Cập nhật KPI chậm mỗi ngày chỉ tạo nhiễu và báo động giả; review KPI nhanh mỗi tháng một lần thì vấn đề có thể kéo dài nhiều tuần.

## 7. Sai lầm thường gặp

- Chia đều target năm cho các tháng có tính mùa vụ.
- Chọn màu trạng thái sau khi đã thấy số liệu.
- So số thực tế lũy kế giữa tháng với target của cả tháng.
- Chỉ cảnh báo khi giảm, bỏ lỡ lỗi tracking làm số tăng ảo.
- Tính cả ngày hiện tại vào baseline của chính nó.
- Scorecard có 40 KPI và không có owner.

## Ghi nhớ

- Chọn phương pháp đặt target phù hợp với KPI; kết hợp tham vọng top-down với tính khả thi bottom-up, được owner đồng thuận và giữ cố định trong kỳ.
- Target theo mùa vụ dùng tỷ trọng từng tháng năm trước; làm tròn ở bước cuối để tổng các tháng khớp.
- Quy định trạng thái từ trước; so lũy kế thực tế với lũy kế target.
- Cảnh báo theo độ lệch so với baseline không tính ngày hiện tại, theo cả hai chiều; tinh chỉnh để tránh nhờn cảnh báo.
- Một scorecard: công thức, target, thực tế, trạng thái, tần suất, owner; tần suất review khớp với tốc độ biến động của KPI.
