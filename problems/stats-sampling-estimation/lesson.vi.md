# Chọn mẫu & ước lượng

Bạn hiếm khi thấy được mọi khách hàng hay mọi đơn hàng trong tương lai. Bạn thấy một **mẫu** và ước lượng **tổng thể** từ đó. Chủ đề này nói về việc một ước lượng đáng tin đến mức nào.

## 1. Tổng thể, mẫu, thống kê

- **Tổng thể (population)**: mọi thứ bạn muốn mô tả (mọi khách hàng, mọi đơn trong năm).
- **Mẫu (sample)**: phần bạn thật sự quan sát được.
- **Tham số (parameter)** mô tả tổng thể (AOV thật μ); **thống kê (statistic)** được tính từ mẫu (mean mẫu x̄) và dùng để ước lượng tham số.

## 2. Phương pháp chọn mẫu và sampling bias

| Phương pháp | Cách làm | Ghi chú |
|---|---|---|
| Ngẫu nhiên đơn giản | Mọi đơn vị có cùng cơ hội được chọn | Phương pháp chuẩn mực |
| Phân tầng | Chọn ngẫu nhiên trong từng nhóm (thành phố, hạng) | Bảo đảm nhóm nhỏ có mặt |
| Theo cụm | Chọn ngẫu nhiên cả nhóm (vài cửa hàng), lấy mọi người trong đó | Rẻ hơn, kém chính xác hơn |
| Thuận tiện | Ai dễ tiếp cận thì lấy | Thường bị thiên lệch |

**Sampling bias** xảy ra khi cách thu thập dữ liệu ưu tiên một số đơn vị: khảo sát mức độ hài lòng chỉ gửi cho người đã mở thông báo đẩy sẽ bỏ sót những người không hài lòng đã tắt thông báo. Mẫu lớn hơn nhưng vẫn thiên lệch không sửa được bias; nó chỉ làm đáp án sai trông chính xác hơn.

## 3. Biến thiên mẫu và định lý giới hạn trung tâm

Lấy nhiều mẫu cỡ n thì mean của các mẫu khác nhau. **Định lý giới hạn trung tâm (CLT)** nói rằng với n đủ lớn (thường từ 30, cần nhiều hơn khi dữ liệu rất lệch), phân phối của mean mẫu xấp xỉ **chuẩn**, có tâm tại μ, kể cả khi dữ liệu gốc bị lệch.

![Định lý giới hạn trung tâm: trung bình mẫu gần phân phối chuẩn](/lessons/stats-sampling-estimation/clt.svg)

## 4. Sai số chuẩn

Độ phân tán của mean mẫu giữa các lần lấy mẫu là **sai số chuẩn (standard error)**:

SE = s / √n

- SE giảm theo √n: dữ liệu gấp bốn lần thì SE giảm một nửa.
- Với một tỷ lệ p (tỷ lệ chuyển đổi): SE = √(p(1 − p) / n), trong đó n là số phép thử (số phiên), không phải số ngày.

```python
se = df["amount"].std() / np.sqrt(len(df))
```

## 5. Khoảng tin cậy

Khoảng tin cậy 95% cho mean (mẫu lớn):

![Ý nghĩa của khoảng tin cậy 95%](/lessons/stats-sampling-estimation/ci-coverage.svg)

x̄ ± 1.96 × SE

Ví dụ: n = 100 đơn, mean 250 nghìn, SD 50 nghìn → SE = 5 nghìn → khoảng tin cậy 95% = 240,2 đến 259,8 nghìn.

**Cách hiểu đúng**: nếu lặp lại việc lấy mẫu nhiều lần và mỗi lần dựng một khoảng, khoảng 95% số khoảng đó sẽ chứa mean thật. Nó **không** có nghĩa là "95% đơn hàng nằm trong khoảng này" (đó là khoảng cho từng giá trị riêng lẻ, rộng hơn nhiều) và cũng không phải "mean thật có 95% khả năng chạy vào trong khoảng".

Khoảng tin cậy rộng hơn khi:

- mẫu nhỏ hơn (SE lớn hơn);
- dữ liệu biến động hơn (SD lớn hơn);
- mức tin cậy cao hơn (99% dùng 2.58 thay vì 1.96).

**Độ rộng** của khoảng là 2 × 1.96 × SE; **biên sai số (margin of error)** bằng một nửa độ rộng.

## 6. Báo cáo ước lượng

Hãy viết "AOV 250 nghìn (khoảng tin cậy 95%: 240–260 nghìn, n = 100)" thay vì chỉ "AOV 250 nghìn". Hai kênh có khoảng tin cậy chồng lên nhau nhiều thì chưa thể nói là khác nhau rõ ràng; chủ đề sau sẽ chỉ cách kiểm định điều đó cho đúng.

## Ghi nhớ

- Mẫu ngẫu nhiên, đại diện quan trọng hơn mẫu lớn.
- SE = s / √n với mean và √(p(1 − p) / n) với tỷ lệ.
- Khoảng tin cậy 95% ≈ ước lượng ± 1.96 × SE; hãy báo cáo kèm theo mọi ước lượng dựa trên mẫu.
