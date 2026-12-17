## Hướng giải

1. `||` trả về NULL ngay khi một phần là NULL; `CONCAT` coi NULL là rỗng nhưng vẫn giữ dấu phân cách bạn viết.
2. `CONCAT_WS(sep, a, b)` chỉ đặt `sep` giữa các phần khác NULL.
3. `LENGTH` đếm số ký tự.

## Query tham khảo

```sql
SELECT
    lead_id,
    CONCAT_WS(' - ', INITCAP(TRIM(full_name)), INITCAP(TRIM(city))) AS badge,
    LENGTH(INITCAP(TRIM(full_name)))                                 AS name_length
FROM leads
ORDER BY lead_id;
```

## Lỗi thường gặp

- || với city NULL làm cả badge thành NULL
- CONCAT vẫn giữ ' - ' khi city là NULL
- đo độ dài tên gốc còn khoảng trắng

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
