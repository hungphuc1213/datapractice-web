# Case study kinh doanh: EDA, cohort & RFM

Chủ đề này ghép mọi thứ lại trên những câu hỏi analyst thực tế: mô tả một chỉ số, phát hiện ngoại lai, tương quan, cohort retention, RFM, funnel, chất lượng kênh, thời gian quay lại mua lần hai và báo cáo kinh doanh hằng tháng. Mỗi mục là một công thức tái sử dụng được.

Ví dụ `orders(order_id, customer_id, ordered_at, amount, channel, is_subscription)` và `events(user_id, step, ts)`.

## 1. Mô tả một chỉ số

```python
s = orders["amount"]
summary = s.describe(percentiles=[0.25, 0.5, 0.75, 0.9])
# count, mean, std, min, 25%, 50%, 75%, 90%, max
summary.to_frame("amount").reset_index(names="stat")
```

**Trung vị** không bị vài đơn cực lớn kéo lệch; trung bình thì có. Khi mean ≫ median, phân phối bị lệch: hãy báo cáo cả hai.

## 2. Ngoại lai theo quy tắc IQR

```python
q1, q3 = s.quantile([0.25, 0.75])
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
orders["is_outlier"] = ~s.between(low, high)
```

`quantile` mặc định dùng nội suy tuyến tính; giữ mặc định trừ khi đề nói khác. Ngoại lai được đánh dấu, không tự động xóa: có thể là đơn VIP thật hoặc lỗi dữ liệu.

## 3. Tương quan giữa các chỉ số khách hàng

```python
cust = orders.groupby("customer_id").agg(orders=("order_id", "count"),
                                         revenue=("amount", "sum"),
                                         avg_order=("amount", "mean"))
cust.corr(method="pearson").round(2)        # hoặc method="spearman" cho tương quan thứ hạng
```

Tương quan đo quan hệ tuyến tính từ −1 đến 1; nó **không** chứng minh quan hệ nhân quả, và một điểm ngoại lai có thể chi phối nó. Spearman an toàn hơn với dữ liệu lệch.

## 4. Cohort retention theo tháng

![Cách đọc ma trận retention theo cohort](/lessons/eda-and-business-case-studies/cohort-retention.svg)

```python
o = orders.assign(month=orders["ordered_at"].dt.to_period("M"))
o["cohort"] = o.groupby("customer_id")["month"].transform("min")
o["age"] = (o["month"] - o["cohort"]).apply(lambda d: d.n)          # số tháng kể từ đơn đầu

active = o.groupby(["cohort", "age"])["customer_id"].nunique().unstack(fill_value=0)
retention = active.div(active[0], axis=0).round(3)                  # chia cho quy mô cohort
```

Cùng logic như SQL: cohort = tháng đầu tiên, đếm khách **không trùng**, chia cho tháng 0. Trừ hai Period theo tháng cho ra một offset có `.n` là số tháng.

## 5. RFM với qcut

```python
ref = pd.Timestamp("2026-07-01")
rfm = orders.groupby("customer_id").agg(
    recency=("ordered_at", lambda x: (ref - x.max()).days),
    frequency=("order_id", "count"),
    monetary=("amount", "sum"),
)
rfm["R"] = pd.qcut(rfm["recency"], 5, labels=[5, 4, 3, 2, 1]).astype(int)          # gần đây → 5
rfm["F"] = pd.qcut(rfm["frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["M"] = pd.qcut(rfm["monetary"], 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["RFM"] = rfm["R"].astype(str) + rfm["F"].astype(str) + rfm["M"].astype(str)
```

- Nhãn đảo ngược cho recency: ít ngày hơn = tốt hơn.
- Frequency có rất nhiều giá trị trùng (nhiều khách chỉ 1 đơn) nên các mốc phân vị bị trùng nhau; xếp hạng trước (`rank(method="first")`) giúp qcut chạy được và là quy ước phổ biến. Làm theo đề.

## 6. Funnel

![Phễu chuyển đổi và tỷ lệ qua từng bước](/lessons/eda-and-business-case-studies/funnel.svg)

```python
steps = ["visit", "view_product", "add_to_cart", "checkout", "purchase"]
users = events.groupby("step")["user_id"].nunique().reindex(steps, fill_value=0)
funnel = users.to_frame("users")
funnel["conv_from_prev"] = (funnel["users"] / funnel["users"].shift(1)).round(3)
funnel["conv_from_top"]  = (funnel["users"] / funnel["users"].iloc[0]).round(3)
```

`reindex(steps)` ép đúng thứ tự nghiệp vụ (groupby sẽ sắp theo bảng chữ cái). Funnel chặt hơn chỉ đếm user đã làm **mọi bước trước đó** (và đúng thứ tự thời gian): kiểm tra định nghĩa trong đề.

## 7. Báo cáo chất lượng kênh

```python
first = orders.sort_values("ordered_at").drop_duplicates("customer_id")[["customer_id", "channel"]]
cust = cust.reset_index().merge(first, on="customer_id")
report = cust.groupby("channel").agg(
    customers=("customer_id", "nunique"),
    repeat_rate=("orders", lambda x: (x >= 2).mean()),
    avg_revenue=("revenue", "mean"),
).round(3).sort_values("avg_revenue", ascending=False).reset_index()
```

Chất lượng kênh là việc khách làm gì **sau khi** được thu hút, nên gán mỗi khách cho kênh của đơn đầu tiên.

## 8. Thời gian tới đơn thứ hai

```python
o = orders.sort_values(["customer_id", "ordered_at"])
o["n"] = o.groupby("customer_id").cumcount() + 1
first_two = o[o["n"] <= 2].pivot(index="customer_id", columns="n", values="ordered_at")
days = (first_two[2] - first_two[1]).dt.days.dropna()
days.median()
```

`cumcount()` đánh số dòng trong mỗi nhóm bắt đầu từ 0. Khách chỉ có một đơn không có ngày thứ hai (NaN) nên bị loại khỏi trung vị, nhưng vẫn tính vào tỷ lệ "chưa quay lại".

## 9. Subscription và mua lẻ

```python
seg = np.where(orders.groupby("customer_id")["is_subscription"].transform("any"), "subscriber", "one-off")
comp = orders.assign(segment=seg).groupby("segment").agg(
    customers=("customer_id", "nunique"),
    orders=("order_id", "count"),
    revenue=("amount", "sum"),
)
comp["orders_per_customer"] = (comp["orders"] / comp["customers"]).round(2)
comp["revenue_share"] = (comp["revenue"] / comp["revenue"].sum()).round(3)
```

Xác định nhóm ở cấp khách hàng trước rồi mới tổng hợp; nếu không một khách có thể rơi vào cả hai nhóm.

## 10. Báo cáo kinh doanh hằng tháng (MBR)

```python
m = orders.set_index("ordered_at").resample("MS").agg(
    orders=("order_id", "count"),
    customers=("customer_id", "nunique"),
    revenue=("amount", "sum"),
)
m["aov"] = (m["revenue"] / m["orders"]).round(0)
m["revenue_mom_pct"] = (m["revenue"].pct_change() * 100).round(1)
m = m.reset_index().rename(columns={"ordered_at": "month"})
```

Bảng MBR tốt gồm: quy mô (số đơn, số khách), giá trị (doanh thu, AOV) và thay đổi so với tháng trước. Sau đó viết 2–3 câu insight: điều gì thay đổi, vì sao (nhóm/kênh nào gây ra) và nên làm gì tiếp theo.

## Checklist trước khi nộp bài

- Áp định nghĩa chỉ số của đề trước (chỉ đơn đã trả tiền? khách không trùng?).
- Ngày tham chiếu cố định; chiều của recency đúng; đã xử lý giá trị trùng khi qcut.
- Các bước funnel đúng thứ tự nghiệp vụ; định nghĩa chặt hay lỏng.
- Phân nhóm ở cấp khách hàng trước khi tổng hợp.
- Mẫu số đúng (quy mô cohort, bước trước, tổng), làm tròn đúng yêu cầu.
