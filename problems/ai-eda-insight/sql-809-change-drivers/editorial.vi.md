## Hướng giải

1. Kiểm tra: tổng `change` phải bằng tổng biến động.
2. Xoay dữ liệu bằng FILTER để giữ cả category chỉ có một quý.
3. Chia mọi mức thay đổi cho cùng một mẫu số để các đóng góp cộng lại bằng tăng trưởng chung.

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
Tính mức đóng góp của từng category vào thay đổi doanh thu giữa hai quý.
Có category chỉ bán ở một trong hai quý. Hãy giữ lại tất cả, quý không có dữ liệu thì tính là 0.
```

## Query tham khảo

```sql
WITH q AS (
    SELECT MIN(quarter) AS q0, MAX(quarter) AS q1 FROM category_revenue
),
c AS (
    SELECT r.category,
           COALESCE(SUM(r.revenue) FILTER (WHERE r.quarter = q.q0), 0) AS revenue_before,
           COALESCE(SUM(r.revenue) FILTER (WHERE r.quarter = q.q1), 0) AS revenue_after
    FROM category_revenue r
    CROSS JOIN q
    GROUP BY r.category
)
SELECT category, revenue_before, revenue_after, revenue_after - revenue_before AS change,
       ROUND((revenue_after - revenue_before) * 100.0 / SUM(revenue_before) OVER (), 2) AS contribution_pp
FROM c
ORDER BY change, category;
```

## Lỗi thường gặp

- INNER JOIN giữa hai quý làm mất category mới và category đã ngừng bán
- chia cho doanh thu của chính category đó

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
