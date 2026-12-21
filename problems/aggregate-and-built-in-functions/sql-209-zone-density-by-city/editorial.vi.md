## Hướng làm

1. Chuẩn hóa tên thành phố trong một CTE: gộp mọi chuỗi khoảng trắng thành một dấu cách, rồi `TRIM`, `INITCAP`, và biến chuỗi rỗng thành NULL rồi thành 'Unknown' bằng `COALESCE(NULLIF(...), 'Unknown')`. Nếu không, một thành phố sẽ bị tách thành nhiều nhóm.
2. Nhóm theo tên thành phố đã làm sạch, đếm số khu vực và cộng dân số.
3. Mật độ là tỉ số của các tổng, `SUM(population) / SUM(area_km2)`, không phải trung bình mật độ từng khu vực. Bảo vệ phép chia bằng `NULLIF(..., 0)`.
4. Các cột còn lại dùng `SQRT`, `LENGTH(population::text)` và `COUNT(*) FILTER (...)`.

## Câu truy vấn mẫu

```sql
WITH normalised AS (
    SELECT
        COALESCE(
            INITCAP(NULLIF(TRIM(REGEXP_REPLACE(city, '\s+', ' ', 'g')), '')),
            'Unknown'
        )            AS city,
        area_km2,
        population,
        launch_year
    FROM city_zones
)
SELECT
    city,
    COUNT(*)                                                         AS zone_count,
    SUM(population)                                                  AS total_population,
    ROUND(SUM(population)::numeric / NULLIF(SUM(area_km2), 0), 2)    AS density_per_km2,
    ROUND(AVG(SQRT(area_km2))::numeric, 2)                           AS avg_side_km,
    MAX(LENGTH(population::text))                                    AS max_pop_digits,
    COUNT(*) FILTER (WHERE launch_year >= 2025)                      AS launched_2025_plus
FROM normalised
GROUP BY city
ORDER BY zone_count DESC, city;
```

## Lỗi thường gặp

- Lấy trung bình mật độ từng khu vực thay vì chia hai tổng
- COUNT(CASE ... ELSE 0 END) → đếm mọi khu vực, không chỉ các khu vực mới triển khai
- Chỉ TRIM + INITCAP (không gộp khoảng trắng) → 'Kessel  Bay' và 'Kessel Bay' thành hai nhóm riêng

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
