## Hướng giải

1. `AGE(sau, trước)` trả về khoảng thời gian theo năm, tháng, ngày, tính đúng tháng lịch và năm nhuận.
2. `EXTRACT(YEAR FROM AGE(...))` = số năm tròn; tổng số tháng = năm × 12 + tháng.
3. `DATE - DATE` trả về số ngày nguyên.

## Query tham khảo

```sql
WITH a AS (
    SELECT
        member_id,
        joined_on,
        EXTRACT(YEAR FROM AGE(DATE '2026-01-01', birth_date))::int AS age,
        AGE(DATE '2026-01-01', joined_on)                         AS tenure
    FROM members
)
SELECT
    member_id,
    age,
    CASE WHEN age < 25 THEN 'Under 25' WHEN age <= 34 THEN '25-34' ELSE '35+' END AS age_group,
    DATE '2026-01-01' - joined_on                                                   AS days_member,
    (EXTRACT(YEAR FROM tenure) * 12 + EXTRACT(MONTH FROM tenure))::int             AS member_months
FROM a
ORDER BY member_id;
```

## Lỗi thường gặp

- trừ năm sinh: người sinh 2000-12-31 thành 26 tuổi thay vì 25
- chia số ngày cho 365 rồi cắt: năm nhuận làm lệch ngày sinh
- member_months chỉ đọc phần MONTH của AGE, quên phần năm

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
