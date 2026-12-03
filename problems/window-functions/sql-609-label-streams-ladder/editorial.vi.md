## Hướng làm

1. CTE: các bài của nghệ sĩ đã ký hợp đồng (label khác NULL) có lượt nghe, kèm `COUNT(*) OVER (PARTITION BY label)` = số bài của hãng.
2. Giữ các hãng có ít nhất 2 bài.
3. Trong mỗi hãng, sắp theo lượt nghe từ cao xuống thấp, `LEAD(track_title)` và `LEAD(monthly_streams)` đọc bài **kế tiếp** phía dưới bậc thang; mức giảm là lượt nghe hiện tại trừ bài kế tiếp.
4. Tỉ trọng của hãng: `100.0 * monthly_streams / SUM(monthly_streams) OVER (PARTITION BY label)`, làm tròn 2 chữ số thập phân.

## Câu truy vấn mẫu

```sql
WITH signed AS (
    SELECT
        t.track_id,
        t.track_title,
        a.label,
        t.monthly_streams,
        COUNT(*) OVER (PARTITION BY a.label) AS tracks_in_label
    FROM tracks t
    INNER JOIN artists a
        ON a.artist_id = t.artist_id
    WHERE a.label IS NOT NULL
      AND t.monthly_streams IS NOT NULL
)
SELECT
    track_id,
    track_title,
    label,
    monthly_streams,
    LEAD(track_title)     OVER (PARTITION BY label ORDER BY monthly_streams DESC, track_id) AS next_title,
    LEAD(monthly_streams) OVER (PARTITION BY label ORDER BY monthly_streams DESC, track_id) AS next_streams,
    monthly_streams
      - LEAD(monthly_streams) OVER (PARTITION BY label ORDER BY monthly_streams DESC, track_id) AS streams_drop,
    ROUND(100.0 * monthly_streams / SUM(monthly_streams) OVER (PARTITION BY label), 2) AS pct_of_label
FROM signed
WHERE tracks_in_label >= 2;
```

## Lỗi thường gặp

- Quên quy tắc 'ít nhất 2 bài'
- Sắp theo lượt nghe ASC → LEAD trả về bài lớn hơn kế tiếp, mức giảm bị âm
- SUM(...) OVER () → tỉ trọng trên mọi bài đã ký hợp đồng thay vì trên hãng

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
