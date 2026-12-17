## Hướng giải

1. `COALESCE(a, b, c)` trả về đối số đầu tiên khác NULL.
2. `NULLIF(TRIM(email), '')` trả về NULL khi email trống, nên COALESCE chuyển sang phone.
3. Một hằng số ở cuối là giá trị dự phòng.

## Query tham khảo

```sql
SELECT
    lead_id,
    COALESCE(NULLIF(TRIM(email), ''), phone, 'no contact') AS contact,
    COALESCE(source, 'Unknown')                       AS source
FROM leads
ORDER BY lead_id;
```

## Lỗi thường gặp

- giữ email trống làm kênh liên hệ
- ưu tiên số điện thoại trước email
- nối email và phone bằng ||: chỉ cần một NULL là cả contact thành NULL

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
