# Case study: business review e-commerce

Chủ đề cuối của Intermediate SQL ghép mọi thứ bạn đã học (CTE, window function, FILTER, ROLLUP, cohort) thành bản **business review hằng tháng** của NovaMart, một sàn thương mại điện tử giả lập. Đây là loại báo cáo Data Analyst trình bày cho ban lãnh đạo mỗi tháng.

## 1. Dữ liệu

```
customers (customer_id PK, city, signup_date)
orders    (order_id PK, customer_id FK, order_date, status, amount)
```

`status` gồm `'delivered'`, `'cancelled'`, `'returned'`. Doanh thu chỉ tính đơn `delivered`.

## 2. Một bản business review trả lời gì

| Câu hỏi | Chỉ số | Kỹ thuật SQL |
|---|---|---|
| Doanh thu đang đi lên hay đi xuống? | revenue, MoM %, YTD | `DATE_TRUNC`, `LAG`, `SUM() OVER (PARTITION BY năm ORDER BY tháng)` |
| Tăng trưởng đến từ đâu? | khách mới và khách quay lại | `MIN() OVER (PARTITION BY khách)`, `FILTER` |
| Thị trường nào dẫn đầu? | top thành phố mỗi quý | `DENSE_RANK() OVER (PARTITION BY quý …)` |
| Khách có quay lại không? | repeat rate trong 30 ngày | `MIN() OVER`, `BOOL_OR` |
| Ta đang mất gì? | tỉ lệ hủy, trả, doanh thu mất | `FILTER`, `ROLLUP` |
| Tóm tắt một trang | bảng KPI theo tháng | nhiều CTE tổng hợp rồi JOIN |

## 3. MoM và YTD

```sql
WITH m AS (
    SELECT DATE_TRUNC('month', order_date)::date AS month_start, SUM(amount) AS revenue
    FROM orders WHERE status = 'delivered' GROUP BY 1
)
SELECT month_start, revenue,
       ROUND((revenue - LAG(revenue) OVER (ORDER BY month_start)) * 100.0
             / LAG(revenue) OVER (ORDER BY month_start), 1) AS mom_pct,
       SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month_start)
                          ORDER BY month_start) AS ytd_revenue
FROM m;
```

- MoM chia cho **tháng trước**, không chia cho tháng hiện tại.
- YTD bắt đầu lại mỗi tháng 1 nhờ `PARTITION BY` năm.
- Tháng không có đơn sẽ không có dòng: nếu cần, tạo dãy tháng bằng `generate_series` trước.

## 4. Khách mới và khách quay lại

Khách là **mới** trong tháng có đơn delivered đầu tiên, và **quay lại** ở các tháng sau:

```sql
MIN(DATE_TRUNC('month', order_date)::date) OVER (PARTITION BY customer_id) AS first_month
```

Định nghĩa phải nói rõ: tháng đầu tiên tính theo đơn **delivered** hay mọi đơn? theo tháng đăng ký hay tháng mua? Mỗi lựa chọn cho một con số khác nhau, nên ghi định nghĩa ngay dưới biểu đồ.

## 5. Bảng KPI: tổng hợp riêng rồi mới ghép

Các chỉ số đến từ nhiều bảng có grain khác nhau (đơn hàng, đăng ký). Đừng JOIN bảng thô rồi mới đếm (fan-out). Hãy đưa từng nguồn về **cùng grain tháng** trong CTE riêng, rồi JOIN các bảng đã tổng hợp:

```sql
WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month_start, … FROM orders GROUP BY 1),
     s AS (SELECT DATE_TRUNC('month', signup_date)::date AS month_start, COUNT(*) AS new_signups
           FROM customers GROUP BY 1)
SELECT m.*, COALESCE(s.new_signups, 0) AS new_signups
FROM m LEFT JOIN s ON s.month_start = m.month_start;
```

## 6. Từ con số đến câu chuyện

Query chỉ là một nửa công việc. Với mỗi bảng kết quả, hãy viết:

1. **Điều gì đã xảy ra?** "Doanh thu tháng 3 tăng 18% so với tháng 2."
2. **Vì sao?** "70% mức tăng đến từ khách quay lại ở Hà Nội."
3. **Nên làm gì?** "Mở rộng chương trình thành viên sang Đà Nẵng, nơi tỉ lệ mua lại thấp nhất."

Mỗi bài trong chủ đề có phần "Insight" gợi ý câu hỏi để bạn luyện bước này.

## Checklist

- Ghi định nghĩa mỗi chỉ số (trạng thái nào, mốc thời gian nào).
- MoM chia cho kỳ trước; YTD reset theo năm.
- Xếp hạng trong từng kỳ bằng `PARTITION BY`.
- Tổng hợp từng nguồn về cùng grain rồi mới JOIN.
- Mỗi bảng số đi kèm một câu kết luận và một đề xuất.
