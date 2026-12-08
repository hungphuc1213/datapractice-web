# Window Function chuyên sâu

`GROUP BY` gộp dòng: mỗi nhóm còn một dòng. **Window function** tính trên một nhóm dòng nhưng **giữ nguyên từng dòng**. Nhờ vậy bạn có thể đặt "streams của bài này" cạnh "trung bình của genre", xếp hạng bài hát, tính lũy kế hay so sánh với bài phát hành trước.

Bảng ví dụ `tracks`:

| track_id | artist | genre | released | streams |
|---|---|---|---|---|
| 1 | Mai | pop | 2021-03-01 | 500 |
| 2 | Mai | pop | 2022-06-10 | 800 |
| 3 | Mai | pop | 2024-01-05 | 800 |
| 4 | Long | rock | 2020-09-01 | 300 |
| 5 | Long | rock | 2023-02-14 | 900 |

## 1. Cấu trúc

![GROUP BY gom dòng, window giữ nguyên dòng](/lessons/window-functions/window-vs-group-by.svg)

```sql
function(...) OVER (
  PARTITION BY ...   -- nhóm (tùy chọn): tính lại từ đầu cho mỗi nhóm
  ORDER BY ...       -- thứ tự trong nhóm (cần cho xếp hạng, LAG, lũy kế)
  ROWS BETWEEN ...   -- frame (tùy chọn): những dòng nào quanh dòng hiện tại
)
```

## 2. Hàm tổng hợp dùng như window

```sql
SELECT track_id, genre, streams,
       AVG(streams) OVER ()                    AS catalog_avg,  -- toàn bảng
       AVG(streams) OVER (PARTITION BY genre)  AS genre_avg,
       streams - AVG(streams) OVER (PARTITION BY genre) AS vs_genre
FROM tracks;
```

| track_id | genre | streams | catalog_avg | genre_avg | vs_genre |
|---|---|---|---|---|---|
| 1 | pop | 500 | 660 | 700 | -200 |
| 4 | rock | 300 | 660 | 600 | -300 |

`OVER ()` = toàn bộ kết quả. So với GROUP BY: ở đây vẫn giữ đủ 5 dòng.

Tỷ trọng trong nhóm: `100.0 * streams / SUM(streams) OVER (PARTITION BY genre)`.

## 3. Xếp hạng: ROW_NUMBER, RANK, DENSE_RANK

Các bài pop theo streams giảm dần (800, 800, 500):

![ROW_NUMBER, RANK và DENSE_RANK khi bằng điểm](/lessons/window-functions/ranking-ties.svg)

| streams | ROW_NUMBER | RANK | DENSE_RANK |
|---|---|---|---|
| 800 | 1 | 1 | 1 |
| 800 | 2 | 1 | 1 |
| 500 | 3 | 3 | 2 |

- `ROW_NUMBER`: luôn duy nhất (đồng hạng bị tách tùy ý nếu bạn không thêm cột phụ).
- `RANK`: đồng hạng cùng số, sau đó nhảy cách (1, 1, 3), giống bảng xếp hạng thể thao.
- `DENSE_RANK`: đồng hạng cùng số, không nhảy cách (1, 1, 2).

```sql
SELECT genre, track_id, streams,
       DENSE_RANK() OVER (PARTITION BY genre ORDER BY streams DESC) AS rnk
FROM tracks;
```

Top-N mỗi nhóm: tính hạng trong CTE, rồi `WHERE rnk <= 2` ở ngoài (window function chạy sau WHERE).

`NTILE(4) OVER (ORDER BY streams)` chia dòng thành 4 nhóm (tứ phân vị).

## 4. LAG và LEAD: dòng trước / dòng sau

```sql
SELECT artist, track_id, released,
       LAG(released) OVER (PARTITION BY artist ORDER BY released) AS prev_release,
       EXTRACT(YEAR FROM AGE(released, LAG(released) OVER (PARTITION BY artist ORDER BY released))) AS years_since_prev
FROM tracks;
```

| artist | track_id | released | prev_release |
|---|---|---|---|
| Mai | 1 | 2021-03-01 | NULL |
| Mai | 2 | 2022-06-10 | 2021-03-01 |
| Mai | 3 | 2024-01-05 | 2022-06-10 |

- Dòng đầu mỗi partition: NULL. `LAG(x, 1, 0)` cho giá trị mặc định.
- `LEAD` nhìn về sau. Chênh lệch so với trước: `x - LAG(x) OVER (…)`.

## 5. Lũy kế và trung bình trượt

Có `ORDER BY` bên trong OVER thì hàm tổng hợp thành lũy kế:

```sql
SELECT artist, released, streams,
       SUM(streams) OVER (PARTITION BY artist ORDER BY released) AS running_streams
FROM tracks;
```

Mai: 500, 1300, 2100.

**Bẫy frame:** frame mặc định khi có ORDER BY là `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`. Với `RANGE`, các dòng **bằng nhau** ở giá trị ORDER BY được tính cùng lúc, nên hai bài phát hành cùng ngày có cùng số lũy kế. Dùng `ROWS` để tính chặt từng dòng:

```sql
-- Trung bình trượt 3 tháng (tháng hiện tại + 2 dòng trước)
AVG(streams) OVER (PARTITION BY genre ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
```

Những dòng đầu chỉ có 1 rồi 2 giá trị để tính trung bình. Nếu đề muốn NULL khi chưa đủ 3 tháng, kiểm tra `COUNT(*) OVER (cùng frame) = 3`.

## 6. FIRST_VALUE, LAST_VALUE

```sql
SELECT genre, track_id, streams,
       FIRST_VALUE(track_id) OVER (PARTITION BY genre ORDER BY streams DESC) AS top_track,
       LAST_VALUE(track_id) OVER (PARTITION BY genre ORDER BY streams DESC
                                  ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS bottom_track
FROM tracks;
```

`LAST_VALUE` cần frame đầy đủ, nếu không nó chỉ trả về dòng hiện tại. Thường đơn giản hơn: `MIN`/`MAX` trên partition, hoặc `FIRST_VALUE` với thứ tự ngược lại.

## 7. Window function chạy ở bước nào

Thứ tự: FROM → WHERE → GROUP BY → HAVING → **window function** → danh sách SELECT → ORDER BY → LIMIT.

Vì vậy bạn có thể áp window **lên trên** GROUP BY (ví dụ xếp hạng genre theo tổng streams):

```sql
SELECT genre, SUM(streams) AS total,
       RANK() OVER (ORDER BY SUM(streams) DESC) AS genre_rank
FROM tracks
GROUP BY genre;
```

Ngược lại, không thể lọc kết quả window trong WHERE/HAVING: phải bọc query trong CTE.

## Checklist trước khi nộp bài

- Cần giữ mọi dòng? Dùng window, không dùng GROUP BY.
- `PARTITION BY` đúng (theo artist? theo genre?) và `ORDER BY` đúng (theo ngày? theo streams giảm dần?).
- Đồng hạng: ROW_NUMBER, RANK hay DENSE_RANK theo định nghĩa của đề.
- Lũy kế / trượt: dùng frame `ROWS` khi ngày có thể trùng hoặc cần "N dòng gần nhất".
- Lọc theo kết quả window? Dùng CTE trước.
