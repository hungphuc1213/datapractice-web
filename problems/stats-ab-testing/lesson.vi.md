# A/B testing ứng dụng

**A/B test** (thí nghiệm ngẫu nhiên có đối chứng) là cách đáng tin cậy nhất để biết một thay đổi có thật sự tạo ra cải thiện hay không: người dùng được chia ngẫu nhiên giữa phiên bản hiện tại (A, **đối chứng**) và phiên bản mới (B, **thử nghiệm**), nên khác biệt có hệ thống duy nhất giữa hai nhóm chính là thay đổi đó.

## 1. Các bước của một A/B test

1. **Giả thuyết và chỉ số**: "Trang thanh toán một bước làm tăng tỷ lệ thanh toán thành công." Chọn một **chỉ số chính** và các **guardrail metric** không được xấu đi (tỷ lệ hoàn tiền, thời gian tải trang, số ticket hỗ trợ).
2. **Hiệu ứng nhỏ nhất cần phát hiện (MDE)**: mức cải thiện nhỏ nhất đáng để tung ra, ví dụ +1 điểm phần trăm.
3. **Cỡ mẫu và thời gian chạy**: tính số người dùng mỗi nhóm cần có, rồi chạy trọn tuần để bao cả hành vi ngày thường và cuối tuần.
4. **Chia ngẫu nhiên và chạy**: chia theo người dùng (không theo phiên); không thay đổi thí nghiệm giữa chừng.
5. **Kiểm tra dữ liệu**: lệch tỷ lệ chia mẫu (dự kiến 50/50 mà ra 45/55 là dấu hiệu có lỗi), lỗi tracking.
6. **Phân tích**: độ lớn tác động, khoảng tin cậy, p-value, guardrail.
7. **Quyết định và ghi lại**: rollout, cải tiến tiếp hay dừng, và ghi lại điều học được.

![Các bước của một A/B test](/lessons/stats-ab-testing/ab-flow.svg)

## 2. Uplift

Với tỷ lệ chuyển đổi cr_A = 5,0% và cr_B = 6,0%:

![Đọc kết quả A/B kèm khoảng tin cậy](/lessons/stats-ab-testing/ab-result.svg)

- **chênh lệch tuyệt đối**: 6,0 − 5,0 = **1,0 điểm phần trăm**;
- **uplift tương đối**: (6,0 / 5,0 − 1) × 100 = **+20%**.

Luôn nói rõ bạn đang báo cáo con số nào; "+20%" và "+1 điểm" mô tả cùng một kết quả.

## 3. Ý nghĩa thống kê: z-test hai tỷ lệ

Theo H0, hai biến thể có chung một tỷ lệ chuyển đổi, ước lượng bằng tỷ lệ **gộp** p̂ = tổng chuyển đổi / tổng người dùng:

z = (cr_B − cr_A) / √(p̂ (1 − p̂) (1/n_A + 1/n_B))

|z| > 1.96 nghĩa là p < 0,05 (hai phía). Ví dụ: 2.000 người dùng mỗi nhóm, 5,0% so với 6,0% → p̂ = 5,5%, z ≈ 1,39, **chưa có ý nghĩa thống kê**: uplift tương đối 20% trên mẫu này vẫn có thể chỉ là nhiễu.

```python
g = df.groupby("variant")["converted"].agg(["count", "sum"])
```

## 4. Cỡ mẫu

Công thức gần đúng khi so sánh hai tỷ lệ ở α = 5% (hai phía) và power 80%:

n mỗi nhóm ≈ (1.96 + 0.84)² × (p_A(1 − p_A) + p_B(1 − p_B)) / (p_B − p_A)²

Từ 5% lên 6%: n ≈ 7,84 × (0,0475 + 0,0564) / 0,0001 ≈ **8.150 người dùng mỗi nhóm**. MDE giảm một nửa thì cỡ mẫu tăng khoảng bốn lần, nên hãy thống nhất MDE với bên kinh doanh trước khi chạy.

## 5. Guardrail metric và quyết định

Một biến thể có thể thắng ở chỉ số chính mà vẫn là ý tưởng tồi: trang thanh toán chuyển đổi tốt hơn nhưng làm tỷ lệ hoàn tiền tăng gấp đôi thì vẫn lỗ. Hãy viết quy tắc quyết định từ trước, ví dụ:

> Rollout nếu tỷ lệ chuyển đổi tăng có ý nghĩa thống kê (z > 1.96) **và** tỷ lệ hoàn tiền không tăng quá 10%; ngược lại thì chờ.

## 6. Các lỗi thường gặp

- **Peeking (xem kết quả liên tục)**: kiểm tra mỗi ngày và dừng ngay khi p < 0,05 làm tỷ lệ dương tính giả cao hơn 5% rất nhiều. Hãy cố định cỡ mẫu hoặc dùng phương pháp dành cho kiểm định tuần tự.
- **Lấy trung bình tỷ lệ theo ngày** thay vì chia trên tổng.
- **Quá nhiều chỉ số hoặc phân khúc**: kiểm tra 20 phân khúc thì khoảng một phân khúc sẽ "có ý nghĩa" chỉ do ngẫu nhiên.
- **Hiệu ứng mới lạ (novelty effect)**: người dùng bấm vào thiết kế mới chỉ vì nó mới; hãy chạy đủ lâu để hiệu ứng này qua đi.
- **Hiệu ứng mạng lưới**: ở sàn thương mại hay mạng xã hội, người dùng nhóm thử nghiệm có thể ảnh hưởng đến nhóm đối chứng.

## Ghi nhớ

- Việc chia ngẫu nhiên là thứ giúp A/B test chứng minh được nhân quả.
- Báo cáo uplift tương đối **và** chênh lệch tuyệt đối, kèm z-test hoặc khoảng tin cậy.
- Tính cỡ mẫu từ MDE; không xem kết quả liên tục rồi dừng sớm.
- Quyết định dựa trên cả chỉ số chính lẫn guardrail.
