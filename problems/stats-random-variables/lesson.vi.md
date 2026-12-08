# Biến ngẫu nhiên & phân phối thường gặp

**Biến ngẫu nhiên** là một con số có giá trị phụ thuộc vào may rủi: số đơn trong giờ tới, lợi nhuận từ một khách nhận voucher, thời gian giao của đơn kế tiếp. Một vài phân phối chuẩn mực mô tả được phần lớn các biến này.

## 1. Rời rạc và liên tục

| Loại | Giá trị | Ví dụ |
|---|---|---|
| **Rời rạc** | Đếm được (0, 1, 2…) | Số đơn mỗi giờ, số người chuyển đổi trong 20 người ghé thăm |
| **Liên tục** | Bất kỳ giá trị nào trong một khoảng | Thời gian giao, doanh thu, cân nặng |

Biến rời rạc có xác suất cho từng giá trị; biến liên tục có xác suất cho từng khoảng ("từ 20 đến 30 phút").

## 2. Giá trị kỳ vọng và phương sai

**Giá trị kỳ vọng** là trung bình dài hạn của một biến ngẫu nhiên:

E[X] = Σ x × P(X = x)

Một chiến dịch voucher: 15% khách được nhắm tới dùng voucher và mua thêm (lợi nhuận +80 nghìn), 25% dùng voucher mà không tạo thêm lợi nhuận (−20 nghìn, chi phí voucher), 60% bỏ qua (0). Lợi nhuận kỳ vọng mỗi khách = 0,15 × 80 + 0,25 × (−20) + 0,60 × 0 = **7 nghìn**. Các kết quả lỗ phải được giữ trong tổng; bỏ chúng đi thì chiến dịch nào cũng trông tốt hơn thực tế.

**Phương sai** Var(X) = E[(X − E[X])²] đo mức dao động của từng kết quả quanh giá trị trung bình đó; hai chiến dịch có cùng kỳ vọng vẫn có thể mang rủi ro rất khác nhau.

## 3. Bernoulli

Một phép thử có/không với xác suất "có" là p: người dùng có bấm hay không, giao dịch thành công hay không. Mean p, phương sai p(1 − p).

## 4. Binomial

Số lần "có" trong **n phép thử độc lập** cùng xác suất p. Ví dụ: 20 người ghé thăm, mỗi người chuyển đổi với p = 0,1.

![Phân phối nhị thức và xác suất phần đuôi](/lessons/stats-random-variables/binomial.svg)

P(X = k) = C(n, k) pᵏ (1 − p)ⁿ⁻ᵏ   mean = np   phương sai = np(1 − p)

P(ít nhất 3 người chuyển đổi) = 1 − P(0) − P(1) − P(2) ≈ **0,323**. Số chuyển đổi kỳ vọng = 20 × 0,1 = 2.

```python
from math import comb
sum(comb(20, k) * 0.1**k * 0.9**(20 - k) for k in range(3))   # P(X <= 2) ≈ 0,677
```

## 5. Poisson

Số sự kiện trong một khoảng cố định khi các sự kiện xảy ra độc lập với tốc độ trung bình λ: số đơn mỗi giờ, số ticket hỗ trợ mỗi ngày, số lần app bị crash mỗi tuần.

![Phân phối Poisson: xác suất vượt công suất](/lessons/stats-random-variables/poisson.svg)

P(X = k) = e^(−λ) λᵏ / k!   mean = phương sai = λ

Với λ = 4 đơn mỗi giờ, P(nhiều hơn 6 đơn) = 1 − P(X ≤ 6) ≈ **0,11**: cứ khoảng chín giờ thì có một giờ đông cần bố trí thêm người. Nếu phương sai trong dữ liệu lớn hơn mean nhiều, các sự kiện không độc lập (dồn cục, khuyến mãi) và Poisson sẽ đánh giá thấp các đỉnh.

## 6. Normal

Đường cong hình chuông liên tục với mean μ và SD σ (xem chủ đề Phân phối). Nó mô tả nhiều đại lượng đo lường và, quan trọng nhất, phân phối của **trung bình mẫu** (định lý giới hạn trung tâm, chủ đề sau). Binomial với n lớn cũng gần chuẩn, đó là lý do z-test dùng được cho tỷ lệ chuyển đổi.

## Chọn phân phối

| Câu hỏi | Phân phối |
|---|---|
| Người dùng này có chuyển đổi không? | Bernoulli |
| Bao nhiêu trong n người dùng chuyển đổi? | Binomial |
| Có bao nhiêu sự kiện trong một giờ / một ngày? | Poisson |
| Một số đo hoặc trung bình của nhiều giá trị | Normal |

## Ghi nhớ

- E[X] = Σ x × P(x): so sánh các phương án bằng giá trị kỳ vọng, và giữ các khoản lỗ trong tổng.
- Binomial đếm số lần thành công trong n phép thử; Poisson đếm số sự kiện trong một khoảng.
- Mỗi phân phối dựa trên giả định (độc lập, tốc độ không đổi); hãy đối chiếu với dữ liệu.
