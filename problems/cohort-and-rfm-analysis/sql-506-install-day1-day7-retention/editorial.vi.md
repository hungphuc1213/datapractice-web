## Hướng làm

1. Cohort là ngày cài đặt **đầu tiên** của mỗi học viên (`MIN`), vì một số học viên cài lại trên thiết bị thứ hai.
2. Ngày hoạt động là các ngày khác nhau có sự kiện bài học; install, uninstall và reinstall không tính là hoạt động.
3. Với mỗi học viên, đánh dấu họ có hoạt động đúng vào ngày +1 và đúng vào ngày +7 không (`install_date + 1`, `install_date + 7`), dùng `MAX(CASE ...)` trên một LEFT JOIN.
4. Nhóm theo ngày cài đặt: quy mô cohort, tổng các cờ đánh dấu, và tỉ lệ giữ chân làm tròn 2 chữ số thập phân.

## Câu truy vấn mẫu

```sql
WITH events AS (
    SELECT
        learner_id,
        event_type,
        event_date
    FROM lesson_events
    WHERE learner_id IS NOT NULL
),

installs AS (
    SELECT
        learner_id,
        MIN(event_date) AS install_date   -- first install = cohort
    FROM events
    WHERE event_type = 'install'
    GROUP BY learner_id
),

active_days AS (
    SELECT DISTINCT
        learner_id,
        event_date
    FROM events
    WHERE event_type IN ('lesson_start', 'lesson_complete')
),

retention AS (
    SELECT
        i.learner_id,
        i.install_date,
        MAX(CASE WHEN a.event_date = i.install_date + 1 THEN 1 ELSE 0 END) AS is_d1,
        MAX(CASE WHEN a.event_date = i.install_date + 7 THEN 1 ELSE 0 END) AS is_d7
    FROM installs i
    LEFT JOIN active_days a
        ON a.learner_id = i.learner_id
    GROUP BY i.learner_id, i.install_date
)

SELECT
    install_date,
    COUNT(*)                                AS cohort_size,
    SUM(is_d1)                              AS d1_learners,
    SUM(is_d7)                              AS d7_learners,
    ROUND(SUM(is_d1) * 100.0 / COUNT(*), 2) AS d1_retention_pct,
    ROUND(SUM(is_d7) * 100.0 / COUNT(*), 2) AS d7_retention_pct
FROM retention
GROUP BY install_date
ORDER BY install_date;
```

## Lỗi thường gặp

- Dùng MAX(event_date) của các lượt cài → học viên cài trên thiết bị thứ hai bị chuyển sang cohort muộn hơn
- Day 7 = hoạt động vào bất kỳ ngày nào từ ngày 1 đến ngày 7 (khung trượt thay vì đúng ngày)
- Coi mọi sự kiện không phải install là hoạt động → reinstall / uninstall vào ngày 1 hoặc ngày 7 bị tính là giữ chân

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
