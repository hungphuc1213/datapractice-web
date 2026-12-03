# Tương quan & hồi quy tuyến tính

"Chi nhiều hơn cho quảng cáo thì doanh thu có tăng không?" là câu hỏi về mối quan hệ giữa hai biến số. Tương quan đo mức độ hai biến cùng biến động; hồi quy biến mối quan hệ đó thành một công thức để dự báo.

## 1. Vẽ biểu đồ phân tán trước

Hãy vẽ một biến theo biến kia trước khi tính bất cứ thứ gì. Biểu đồ phân tán (scatter plot) cho thấy chiều hướng, hình dạng (thẳng hay cong), các cụm và outlier, những điều mà một hệ số duy nhất không thể hiện được.

## 2. Tương quan Pearson

Hệ số Pearson r đo độ mạnh của quan hệ **tuyến tính**, từ −1 đến 1:

![Biểu đồ phân tán với các mức tương quan khác nhau](/lessons/stats-correlation-regression/pearson-r.svg)

| r | Ý nghĩa |
|---|---|
| gần 1 | Quan hệ tuyến tính thuận chiều mạnh |
| gần 0 | Không có quan hệ **tuyến tính** (vẫn có thể có quan hệ dạng cong) |
| gần −1 | Quan hệ tuyến tính ngược chiều mạnh |

```python
df["ad_spend"].corr(df["revenue"])          # mặc định là Pearson
```

r² (bình phương của r) là tỷ lệ biến động của biến này được giải thích bởi quan hệ tuyến tính với biến kia: r = 0,8 → r² = 0,64, tức 64% biến động doanh thu đi cùng chi phí quảng cáo.

## 3. Tương quan hạng Spearman

Hệ số Spearman ρ là tương quan Pearson trên **hạng** (các giá trị bằng nhau nhận hạng trung bình). Nó đo mọi quan hệ **đơn điệu** (luôn tăng hoặc luôn giảm, không nhất thiết là đường thẳng) và vững với outlier, vì giá trị lớn nhất chỉ đơn giản là hạng n dù nó lớn đến đâu.

```python
df["staff"].rank().corr(df["revenue"].rank())   # Pearson trên hạng trung bình = Spearman
```

Một cửa hàng trong sân bay có doanh thu gấp năm lần các cửa hàng khác có thể kéo hệ số Pearson lệch xa quy luật của mọi cửa hàng còn lại, trong khi Spearman vẫn sát với quy luật đó. Khi hai hệ số khác nhau nhiều, hãy tìm outlier hoặc quan hệ dạng cong.

## 4. Tương quan không phải nhân quả

Một tương quan mạnh có thể đến từ:

- **biến gây nhiễu** tác động lên cả hai biến (doanh số kem và số vụ đuối nước cùng tăng khi trời nóng);
- **nhân quả ngược** (cửa hàng doanh thu cao được bố trí thêm nhân viên, chứ không phải ngược lại);
- **ngẫu nhiên** khi mẫu nhỏ hoặc khi kiểm tra rất nhiều cặp biến.

Muốn khẳng định nhân quả, bạn cần thí nghiệm (A/B test) hoặc một thiết kế cẩn thận loại trừ được các khả năng khác.

## 5. Hồi quy tuyến tính đơn

Hồi quy tìm đường thẳng y = intercept + slope × x làm nhỏ nhất tổng bình phương khoảng cách theo chiều dọc (**bình phương tối thiểu**):

![Đường hồi quy và phần dư](/lessons/stats-correlation-regression/regression-residuals.svg)

slope = cov(x, y) / var(x)   intercept = ȳ − slope × x̄

```python
x, y = df["budget"], df["revenue"]
slope = x.cov(y) / x.var()
intercept = y.mean() - slope * x.mean()
forecast = intercept + slope * 250
```

- **Slope (độ dốc)**: thay đổi kỳ vọng của y khi x tăng thêm một đơn vị. "Mỗi triệu đồng ngân sách tăng thêm đi kèm 3,2 triệu đồng doanh thu."
- **Intercept (hệ số chặn)**: giá trị y dự đoán khi x = 0; thường nằm ngoài vùng dữ liệu và không có nhiều ý nghĩa tự thân.
- **r²**: trong hồi quy đơn, bằng bình phương hệ số Pearson.
- Biến nào là x rất quan trọng: hồi quy ngân sách theo doanh thu cho ra một đường khác.

## 6. Dùng hồi quy có trách nhiệm

- Chỉ dự báo trong (hoặc gần) khoảng giá trị x đã quan sát; **ngoại suy** là giả định đường thẳng cứ thế kéo dài.
- Kiểm tra phần dư (thực tế − dự đoán): nếu phần dư có quy luật thì quan hệ không tuyến tính.
- Hồi quy trên dữ liệu quan sát vẫn chỉ cho thấy liên quan, không chứng minh nhân quả.

## Ghi nhớ

- Xem biểu đồ phân tán rồi mới tính r; r chỉ đo quan hệ tuyến tính.
- Dùng Spearman khi có outlier hoặc quan hệ đơn điệu nhưng dạng cong.
- slope = cov(x, y) / var(x); diễn giải bằng đơn vị kinh doanh và đừng ngoại suy quá xa.
