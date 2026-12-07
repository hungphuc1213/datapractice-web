# Phân tích Cohort & RFM

Hai phân tích được yêu cầu nhiều nhất trong e-commerce, fintech và mô hình subscription:

- **Cohort retention**: trong số user bắt đầu ở tháng X, bao nhiêu phần trăm còn hoạt động sau 1, 2, 3 … tháng?
- **RFM**: chấm điểm mỗi khách theo **R**ecency (mua gần đây cỡ nào), **F**requency (mua thường xuyên cỡ nào) và **M**onetary (chi bao nhiêu), rồi chia nhóm như *Champions* hay *At risk*.

Cả hai đều xây từ kỹ thuật bạn đã biết (GROUP BY, CTE, window function, ngày tháng). Bảng ví dụ `payments(user_id, paid_at, amount)`.

## Phần A: Cohort

![Tam giác retention theo cohort](/lessons/cohort-and-rfm-analysis/cohort-triangle.svg)

### Bước 1: gán mỗi user vào một cohort

Cohort thường là tháng của sự kiện **đầu tiên** đủ điều kiện (đơn trả tiền đầu tiên, cài app, đăng ký):

```sql
WITH first_paid AS (
  SELECT user_id, DATE_TRUNC('month', MIN(paid_at))::date AS cohort_month
  FROM payments
  WHERE amount > 0                 -- chỉ tính "đã trả tiền", theo định nghĩa của đề
  GROUP BY user_id
)
SELECT cohort_month, COUNT(*) AS new_users
FROM first_paid
GROUP BY cohort_month
ORDER BY cohort_month;
```

### Bước 2: số thứ tự tháng của mỗi lần hoạt động

Tháng 0 = chính tháng cohort. Tính chênh lệch theo **tháng lịch**, không phải số ngày / 30:

```sql
WITH first_paid AS (...),
activity AS (
  SELECT DISTINCT p.user_id, f.cohort_month,
         DATE_TRUNC('month', p.paid_at)::date AS active_month
  FROM payments p JOIN first_paid f USING (user_id)
)
SELECT user_id, cohort_month, active_month,
       (EXTRACT(YEAR FROM active_month) - EXTRACT(YEAR FROM cohort_month)) * 12
     + (EXTRACT(MONTH FROM active_month) - EXTRACT(MONTH FROM cohort_month)) AS month_number
FROM activity;
```

31/1 → 1/2 là tháng 1 dù mới qua một ngày; đó là ý nghĩa của "tháng lịch". `DISTINCT` rất quan trọng: user trả tiền 3 lần trong tháng 3 chỉ được tính **một lần** cho tháng 3.

### Bước 3: ma trận retention

```sql
WITH ..., numbered AS (...)
SELECT cohort_month,
       COUNT(DISTINCT user_id) FILTER (WHERE month_number = 0) AS m0,
       COUNT(DISTINCT user_id) FILTER (WHERE month_number = 1) AS m1,
       COUNT(DISTINCT user_id) FILTER (WHERE month_number = 2) AS m2,
       ROUND(100.0 * COUNT(DISTINCT user_id) FILTER (WHERE month_number = 1)
             / COUNT(DISTINCT user_id) FILTER (WHERE month_number = 0), 1) AS m1_pct
FROM numbered
GROUP BY cohort_month
ORDER BY cohort_month;
```

| cohort_month | m0 | m1 | m2 | m1_pct |
|---|---|---|---|---|
| 2026-01-01 | 200 | 80 | 60 | 40.0 |
| 2026-02-01 | 150 | 66 | NULL… | 44.0 |

Mẫu số luôn là **quy mô cohort** (m0), không phải tháng liền trước.

### Retention Day-N (app)

"Retention Day-1 / Day-7" dùng số ngày kể từ khi cài: `active_date - install_date = 1` (hoặc 7). Vẫn chia cho số lượt cài của cohort, và phải xác định "Day 7" là **đúng** ngày thứ 7 hay **trong vòng** 7 ngày: làm theo đề.

## Phần B: RFM

![Điểm RFM và các phân khúc](/lessons/cohort-and-rfm-analysis/rfm-segments.svg)

### Bước 1: giá trị thô của mỗi khách

Chọn **ngày tham chiếu** cố định (đề cho, hoặc ngày sau đơn cuối cùng), không dùng `NOW()`, nếu không đáp án sẽ đổi mỗi ngày.

```sql
WITH rfm_raw AS (
  SELECT user_id,
         DATE '2026-07-01' - MAX(paid_at)::date AS recency_days,   -- càng nhỏ càng tốt
         COUNT(*)                                 AS frequency,
         SUM(amount)                              AS monetary
  FROM payments
  WHERE amount > 0
  GROUP BY user_id
)
SELECT * FROM rfm_raw;
```

### Bước 2: điểm 1–5 bằng NTILE

```sql
SELECT user_id, recency_days, frequency, monetary,
       NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,   -- mua gần nhất → 5
       NTILE(5) OVER (ORDER BY frequency ASC)     AS f_score,   -- mua nhiều nhất → 5
       NTILE(5) OVER (ORDER BY monetary ASC)      AS m_score
FROM rfm_raw;
```

- Cẩn thận chiều sắp xếp: recency thấp là tốt, nên sắp recency **DESC** để điểm tăng khi khách mua gần đây.
- `NTILE` chia các giá trị bằng nhau vào các nhóm một cách tùy ý. Nếu đề dùng ngưỡng cố định (`CASE WHEN recency_days <= 30 THEN 5 …`) thì dùng CASE.
- Thêm tiêu chí phụ (`ORDER BY frequency, user_id`) để NTILE cho kết quả xác định.

### Bước 3: mã RFM và phân nhóm

```sql
SELECT user_id,
       r_score::text || f_score::text || m_score::text AS rfm_code,   -- vd '545'
       CASE
         WHEN r_score >= 4 AND f_score >= 4 THEN 'Champions'
         WHEN r_score >= 3 AND f_score >= 3 THEN 'Loyal'
         WHEN r_score <= 2 AND f_score >= 3 THEN 'At risk'
         WHEN r_score <= 2                  THEN 'Hibernating'
         ELSE 'Potential'
       END AS segment
FROM scored;
```

Quy tắc phân nhóm đến từ nghiệp vụ (và đề bài). Xếp CASE từ quy tắc cụ thể nhất đến chung nhất.

## Kết quả được dùng thế nào

- Cohort: thay đổi onboarding hồi tháng 3 có làm retention tháng 1 của cohort tháng 3 tốt hơn các cohort trước không?
- RFM: gửi ưu đãi kéo lại cho *At risk*, quyền truy cập sớm cho *Champions*, và đo tỷ trọng doanh thu của từng nhóm.

## Checklist

- Cohort = tháng của sự kiện **đủ điều kiện** đầu tiên; mỗi user chỉ tính một lần mỗi tháng (DISTINCT).
- Số thứ tự tháng tính theo tháng lịch; mẫu số = quy mô cohort.
- Ngày tham chiếu RFM cố định, không dùng NOW(); chiều của recency đúng.
- NTILE hay ngưỡng cố định theo đề; có tiêu chí phụ để kết quả xác định.
- CASE phân nhóm xếp từ cụ thể đến chung.
