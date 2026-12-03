## Hướng giải

1. CROSS JOIN với bảng settings một dòng để mọi dòng có ngày snapshot và ngưỡng.
2. Trừ hai DATE cho ra số ngày trong PostgreSQL.
3. Tạo cờ một lần, rồi tổng hợp bằng FILTER; HAVING loại các nhóm quá nhỏ.

## Query tham khảo

```sql
WITH f AS (
    SELECT p.channel,
           CASE WHEN p.level_reached < 5 THEN 'early' ELSE 'engaged' END AS level_group,
           p.is_payer,
           (s.snapshot_date - p.last_active_date) >= s.churn_days AS churned
    FROM players p
    CROSS JOIN report_settings s
)
SELECT channel, level_group, COUNT(*) AS players, COUNT(*) FILTER (WHERE churned) AS churned,
       ROUND(COUNT(*) FILTER (WHERE churned) * 100.0 / COUNT(*), 2) AS churn_rate,
       ROUND(COUNT(*) FILTER (WHERE churned AND is_payer) * 100.0 / NULLIF(COUNT(*) FILTER (WHERE churned), 0), 2) AS payer_share
FROM f
GROUP BY channel, level_group
HAVING COUNT(*) >= 3
ORDER BY churn_rate DESC, channel, level_group;
```

## Lỗi thường gặp

- dùng `>` thay vì `>=` cho ngưỡng rời bỏ
- payer_share chia cho mọi người chơi trong nhóm

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
