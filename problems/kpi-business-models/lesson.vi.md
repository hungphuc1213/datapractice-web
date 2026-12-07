# KPI theo mô hình kinh doanh

KPI phù hợp phụ thuộc vào **cách công ty kiếm tiền**. Một trang e-commerce sống nhờ traffic, conversion và giá trị giỏ hàng; một app subscription sống nhờ giữ chân khách tháng này qua tháng khác; một ví điện tử sống nhờ khối lượng giao dịch và độ ổn định. Chủ đề này trình bày bộ KPI cốt lõi của bốn mô hình phổ biến, công thức đằng sau, và các thói quen SQL giúp con số luôn đúng. Phần bài tập tính từng KPI từ bảng dữ liệu gốc.

## 1. E-commerce

| KPI | Công thức | Lưu ý |
|---|---|---|
| GMV (Gross Merchandise Value) | Tổng giá trị đơn hàng | Phải quy định có tính đơn hủy / trả hàng không; thường chỉ tính đơn hoàn tất |
| Net revenue | GMV − giảm giá − hàng trả − (với marketplace) tiền trả cho người bán | Phần công ty thực sự giữ lại |
| Orders | Số đơn hoàn tất | |
| AOV (Average Order Value) | GMV / số đơn | Tỷ lệ của tổng, không phải trung bình AOV các ngày |
| Conversion rate | Số đơn / số phiên, hoặc số người mua / số người truy cập | Phải nói rõ dùng cách nào (chủ đề 5) |
| Repeat purchase rate | Số khách có ≥ 2 đơn trong kỳ / số khách có ≥ 1 đơn | Tín hiệu về độ trung thành |

![Doanh thu e-commerce dưới dạng metric tree](/lessons/kpi-business-models/ecommerce-tree.svg)

Đẳng thức cốt lõi: **Doanh thu = Số phiên × Conversion rate × AOV**. Mọi thay đổi của doanh thu đến từ một trong ba đòn bẩy này, và mỗi đòn bẩy thuộc về một team khác nhau (marketing, product/UX, ngành hàng/định giá).

**Ví dụ.** 200.000 phiên × conversion 2,5% × AOV 350.000 đồng = 5.000 đơn × 350.000 = **1,75 tỷ đồng**.

## 2. Ví điện tử / thanh toán

| KPI | Công thức / ý nghĩa |
|---|---|
| TPV (Total Payment Volume) | Tổng giá trị các giao dịch thành công |
| Transacting users (MAU) | Số người dùng có ≥ 1 giao dịch thành công trong tháng |
| Số giao dịch mỗi người dùng | Số giao dịch thành công / số người dùng có giao dịch (tần suất) |
| Take rate | Doanh thu từ phí / TPV |
| Payment success rate | Số yêu cầu thanh toán thành công / tổng số yêu cầu thanh toán |
| Doanh thu | TPV × take rate |

Ví có thể tăng TPV nhờ vài giao dịch chuyển tiền lớn trong khi số người dùng hoạt động giảm, nên TPV luôn phải đọc cùng số người dùng có giao dịch và tần suất.

## 3. Subscription (SaaS, streaming, app học tập)

| KPI | Công thức |
|---|---|
| MRR (Monthly Recurring Revenue) | Tổng giá tháng của mọi gói đang hoạt động (gói năm chia 12) |
| Customer churn rate | Số gói bị hủy trong tháng / số gói đang hoạt động đầu tháng |
| Revenue churn | MRR mất đi do hủy và hạ gói / MRR đầu tháng |
| ARPU (Average Revenue Per User) | MRR / số gói đang hoạt động |
| LTV (Lifetime Value), dạng dự báo | ARPU × biên lợi nhuận gộp / churn rate tháng |
| LTV, dạng lịch sử | Doanh thu từ một nhóm khách tính đến nay / số khách trong nhóm (khách chưa mua tính là 0) |
| CAC (Customer Acquisition Cost) | Chi phí sales và marketing / số khách trả phí mới |
| Payback period | CAC / (ARPU × biên lợi nhuận gộp), tính bằng tháng |

**MRR movement** giải thích thay đổi giữa các tháng:

> MRR cuối kỳ = MRR đầu kỳ + MRR mới + MRR nâng gói − MRR hạ gói − MRR bị churn

**Ví dụ.** ARPU = 120.000 đồng, biên lợi nhuận gộp 80%, churn tháng 4% → LTV = 120.000 × 0,8 / 0,04 = **2,4 triệu đồng**. Với CAC = 600.000 đồng thì **LTV / CAC = 4**, payback = 600.000 / 96.000 ≈ **6,3 tháng**.

LTV **dạng lịch sử** đơn giản hơn và là cách tính khi dữ liệu còn ngắn hoặc churn chưa ổn định: bài sql-845 dùng cách này cho từng kênh thu hút khách.

Quy tắc kinh nghiệm nhiều nhà đầu tư dùng: **LTV / CAC ≥ 3** và **payback ≤ 12 tháng**. Dưới 1 nghĩa là mỗi khách mới đều làm công ty lỗ.

Chú ý mẫu số của churn: **số gói đang hoạt động đầu kỳ**. Khách đăng ký rồi hủy ngay trong cùng tháng cần một quy tắc xử lý rõ ràng, nếu không sẽ làm churn bị thổi phồng hoặc bị che mất.

## 4. Marketing / quảng cáo performance

| KPI | Công thức |
|---|---|
| CTR (Click-through rate) | Số click / số lượt hiển thị |
| CPC (Cost per click) | Chi phí / số click |
| CVR (Conversion rate) | Số chuyển đổi / số click |
| CPA (Cost per acquisition) | Chi phí / số chuyển đổi |
| ROAS (Return on ad spend) | Doanh thu quy cho quảng cáo / chi phí |

Chúng liên hệ với nhau: **CPA = CPC / CVR**, và **ROAS = doanh thu mỗi chuyển đổi / CPA**. Một kênh có CTR thấp chưa chắc đã kém: điều quan trọng là CPA và ROAS so với biên lợi nhuận.

Attribution rất quan trọng: cùng một đơn hàng có thể được Facebook, Google và email cùng "nhận công". Luôn ghi rõ mô hình attribution (last click, first click, data-driven) bên cạnh ROAS.

## 5. Marketplace / nền tảng hai phía

Marketplace (gọi xe, giao đồ ăn, sàn thương mại điện tử) cần KPI cho **cả hai phía**:

- Phía cầu: số người mua hoạt động, số đơn mỗi người mua, conversion.
- Phía cung: số người bán / tài xế hoạt động, số sản phẩm đăng bán, tỷ lệ nhận đơn.
- Khớp cung cầu: fill rate (tỷ lệ yêu cầu được phục vụ), thời gian ghép đơn, tỷ lệ hủy.
- Hiệu quả kinh tế: GMV, take rate, chi phí ưu đãi tính theo % GMV.

## 6. Thói quen SQL khi tính KPI kinh doanh

**Tỷ lệ của tổng, không phải trung bình của tỷ lệ.** Tỷ lệ của một nhóm là `SUM(tử số) / SUM(mẫu số)`. Lấy trung bình các tỷ lệ theo ngày sẽ cho một ngày vắng khách trọng số ngang với một ngày đông khách.

```sql
-- CTR theo kênh: tỷ lệ của tổng
SELECT channel,
       SUM(clicks) * 100.0 / NULLIF(SUM(impressions), 0) AS ctr_pct
FROM ad_daily
GROUP BY channel;
```

**Giữ lại ngày trống và nhóm trống.** Ngày không có đơn vẫn phải xuất hiện (tạo bảng lịch rồi `LEFT JOIN`), nếu không trung bình theo ngày sẽ bị đẹp hơn thực tế. Khách chưa mua lần nào vẫn được tính trong "doanh thu trên mỗi khách hàng".

**Bảo vệ phép chia.** `NULLIF(mẫu số, 0)` trả về NULL cho nhóm trống thay vì báo lỗi hoặc ra số 0 giả.

**Thống nhất grain trước khi JOIN.** JOIN bảng đơn hàng với bảng chi tiết sản phẩm trước khi cộng giá trị đơn sẽ nhân GMV lên theo số sản phẩm trong đơn. Hãy tổng hợp mỗi bảng về cùng một grain trước.

## 7. Sai lầm thường gặp

- So sánh GMV giữa các tháng có cách tính đơn hủy khác nhau.
- Tính AOV bằng trung bình AOV của các ngày.
- Dùng tổng số khách hàng thay vì số khách đang hoạt động đầu kỳ làm mẫu số của churn.
- Đọc ROAS mà không biết mô hình attribution hay biên lợi nhuận.
- Chỉ nhìn TPV của ví mà bỏ lỡ việc số người dùng hoạt động giảm.

## Ghi nhớ

- E-commerce: GMV, net revenue, AOV, conversion; Doanh thu = Số phiên × CR × AOV.
- Thanh toán: TPV, số người dùng có giao dịch, tần suất, take rate, success rate.
- Subscription: MRR (và MRR movement), churn, ARPU, LTV, CAC, payback; LTV / CAC ≥ 3.
- Marketing: CTR, CPC, CVR, CPA, ROAS, luôn kèm mô hình attribution.
- Trong SQL: tỷ lệ của tổng, giữ ngày và nhóm trống, NULLIF cho phép chia, tổng hợp về một grain trước khi JOIN.
