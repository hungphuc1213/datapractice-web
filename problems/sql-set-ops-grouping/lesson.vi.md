# Set operations & GROUP BY nâng cao

Bài này có hai phần. Phần đầu là các phép tập hợp: so sánh hai danh sách (khách mua ở cả hai kênh, khách năm ngoái chưa quay lại). Phần sau là các báo cáo nhiều mức tổng: tổng phụ, tổng chung, bảng pivot, tất cả trong một query.

Bảng ví dụ `sales`:

| sale_id | customer_id | region | channel | category | amount | returned |
|---|---|---|---|---|---|---|
| 1 | 7 | North | online | Phones | 9000000 | false |
| 2 | 7 | North | store | Audio | 1500000 | false |
| 3 | 9 | South | online | Phones | 8000000 | true |
| 4 | 4 | South | store | Laptops | 21000000 | false |

## 1. UNION, INTERSECT, EXCEPT

Ba phép này ghép **kết quả** của hai câu SELECT có cùng số cột và kiểu cột tương thích:

| Phép | Giữ lại | Bỏ trùng? |
|---|---|---|
| `A UNION B` | dòng có trong A hoặc B | có |
| `A UNION ALL B` | mọi dòng của A rồi của B | không |
| `A INTERSECT B` | dòng có trong cả A và B | có |
| `A EXCEPT B` | dòng có trong A mà không có trong B | có |

```sql
-- Khách mua ở cả hai kênh
SELECT customer_id FROM sales WHERE channel = 'online'
INTERSECT
SELECT customer_id FROM sales WHERE channel = 'store';   -- 7
```

- `EXCEPT` có chiều: `A EXCEPT B` khác `B EXCEPT A`.
- Phép so sánh là trên **cả dòng**: nếu mỗi vế có thêm một cột nhãn, nhãn phải giống nhau thì dòng mới được coi là trùng.
- Bản `ALL` (`INTERSECT ALL`, `EXCEPT ALL`) giữ dòng trùng và trừ theo số lần xuất hiện; hiếm khi là thứ bạn cần.
- Chỉ có một `ORDER BY` ở cuối toàn bộ câu. Dùng ngoặc để làm rõ thứ tự khi ghép nhiều phép.

## 2. Tổng hợp có điều kiện với FILTER

```sql
SELECT region,
       SUM(amount) FILTER (WHERE NOT returned)                       AS net_revenue,
       SUM(amount) FILTER (WHERE NOT returned AND channel = 'online') AS online_revenue,
       COUNT(*)    FILTER (WHERE returned)                           AS returned_sales
FROM sales
GROUP BY region;
```

`FILTER (WHERE …)` chỉ tổng hợp các dòng thỏa điều kiện, tương đương `SUM(CASE WHEN … THEN amount END)` nhưng dễ đọc hơn. Nhớ: FILTER không khớp dòng nào thì `SUM` trả NULL, cần `COALESCE(…, 0)`.

Khi cần tỉ lệ trả hàng, **đừng** lọc `returned` ở WHERE: bạn sẽ mất chính những dòng cần đếm.

## 3. Pivot: mỗi giá trị một cột

```sql
SELECT category,
       COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 1), 0) AS jan,
       COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 2), 0) AS feb,
       COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 3), 0) AS mar
FROM sales
WHERE sale_date >= '2026-01-01' AND sale_date < '2026-04-01'
GROUP BY category;
```

SQL không tự tạo cột theo dữ liệu: bạn viết sẵn từng cột.

## 4. GROUPING SETS, ROLLUP, CUBE

| Cú pháp | Tương đương các GROUP BY |
|---|---|
| `GROUPING SETS ((region), (channel), ())` | theo region; theo channel; tổng |
| `ROLLUP (region, category)` | (region, category); (region); () |
| `CUBE (region, category)` | (region, category); (region); (category); () |

```sql
SELECT region, category, SUM(amount) AS revenue
FROM sales
WHERE NOT returned
GROUP BY ROLLUP (region, category);
```

Kết quả gồm dòng chi tiết, mỗi vùng một dòng tổng phụ (`category` là NULL) và một dòng tổng chung (cả hai NULL). Thứ tự cột trong ROLLUP quan trọng: `ROLLUP (region, category)` cho tổng phụ theo vùng, `ROLLUP (category, region)` cho tổng phụ theo danh mục.

## 5. GROUPING(): phân biệt NULL của tổng với NULL thật

`GROUPING(col)` = 1 khi dòng là dòng tổng đã gộp cột đó, 0 khi là dữ liệu thật:

```sql
SELECT CASE WHEN GROUPING(region) = 1 THEN 'All regions' ELSE region END AS region,
       CASE WHEN GROUPING(category) = 1 THEN 'All categories' ELSE category END AS category,
       SUM(amount) AS revenue
FROM sales
GROUP BY ROLLUP (region, category)
ORDER BY GROUPING(region), sales.region, GROUPING(category), sales.category;
```

Dùng `GROUPING()` trong `ORDER BY` để đặt tổng phụ ngay sau nhóm của nó và tổng chung ở cuối. Tổng ở dòng ROLLUP được tính lại trên **toàn bộ dữ liệu gốc**, nên tỉ lệ ở dòng tổng là tỉ lệ thật, không phải trung bình các tỉ lệ con.

## Checklist

- Chọn đúng phép tập hợp và đúng chiều của EXCEPT; bỏ `ALL` nếu không cần trùng.
- Tổng hợp có điều kiện bằng FILTER, nhớ COALESCE về 0.
- Pivot = mỗi cột một FILTER.
- ROLLUP cho tổng phụ theo thứ bậc, CUBE cho mọi tổ hợp, GROUPING SETS cho danh sách tự chọn.
- Ghi nhãn và sắp xếp dòng tổng bằng `GROUPING()`.
