// apps/web/src/lib/i18n-diagnosis.ts
// Wrong-answer hints rendered in the learner's language from the worker's `code` + `params`.
// Mirror of packages/grader/grader/diagnose.py (_MESSAGES). Unknown codes fall back to the English message.
import type { DiagnosisHint } from "./api/models";
import type { Lang } from "./i18n";

type Variant = { sql: string; python?: string };
type Table = Record<string, Variant>;

const EN: Table = {
  hidden_edge_cases: {
    sql: "Your query passes Test cases 1-3 but fails the hidden check (new, private data). Make sure nothing is hard-coded from the public data, then check the edge cases:",
    python: "Your code passes Test cases 1-3 but fails the hidden check (new, private data). Make sure nothing is hard-coded from the public data, then check the edge cases:",
  },
  nulls: {
    sql: "NULL values: COUNT(col) vs COUNT(*), NOT IN with NULL, NULL in WHERE / JOIN conditions.",
    python: "Missing values: NaN in sum / mean / count (count() skips NaN, size() does not), comparisons with NaN are always False, merge keys with NaN.",
  },
  ties_boundaries: {
    sql: "Ties and boundaries: >= vs >, BETWEEN includes both ends, RANK vs ROW_NUMBER.",
    python: "Ties and boundaries: >= vs >, between(..., inclusive=...), rank(method='min' / 'dense' / 'first').",
  },
  empty_groups: {
    sql: "Groups or rows with no match: LEFT JOIN + COALESCE(..., 0) instead of INNER JOIN.",
    python: "Groups or rows with no match: merge(how='left') + fillna(0), or reindex with every category.",
  },
  hardcoding: { sql: "Do not hardcode values (ids, dates, names) seen in the sample data." },
  column_order: {
    sql: "Right columns, wrong order. Expected order: {cols}.",
    python: "Right columns, wrong order. Expected order: {cols}. Select them with df[[...]].",
  },
  columns: {
    sql: "Check the output columns ({detail}). Use the exact names and order of the Output table, with AS aliases where needed.",
    python: "Check the output columns ({detail}). Use the exact names and order of the Output table: rename(columns=...), df[[...]], and reset_index() so group keys become columns.",
  },
  duplicates: {
    sql: "Your result has duplicate rows ({n_act} rows, {n_exp} expected). A JOIN may multiply rows, or DISTINCT / GROUP BY is missing.",
    python: "Your result has duplicate rows ({n_act} rows, {n_exp} expected). A merge may multiply rows (duplicate keys), or drop_duplicates() / groupby is missing.",
  },
  extra_rows: {
    sql: "Your result has more rows than expected ({n_act} vs {n_exp}). A filter may be missing or too loose (status, dates, NULLs), or UNION ALL is used where duplicates must be removed.",
    python: "Your result has more rows than expected ({n_act} vs {n_exp}). A filter may be missing or too loose (mask conditions, dates, NaN), or concat kept duplicates.",
  },
  no_rows: {
    sql: "Your query returns no rows. A condition is never true: check `= NULL` (use IS NULL), NOT IN with NULLs, or a filter on the wrong side of a LEFT JOIN.",
    python: "Your result is empty. A mask is never True: test missing values with isna(), check text case / spaces, and combine conditions with & and | (with parentheses).",
  },
  missing_rows: {
    sql: "Your result has fewer rows than expected ({n_act} vs {n_exp}). A filter may be too strict (> vs >=, BETWEEN bounds), an INNER JOIN may drop unmatched rows (LEFT JOIN?), or a WHERE condition removes NULLs.",
    python: "Your result has fewer rows than expected ({n_act} vs {n_exp}). A filter may be too strict (> vs >=), merge(how='inner') may drop unmatched rows (how='left'?), groupby drops NaN keys (dropna=False), or dropna() removes rows.",
  },
  values_too: { sql: "Some of the rows you return also have different values." },
  order: {
    sql: "All rows are correct but in the wrong order. Check ORDER BY: columns, ASC/DESC, the tie-breaker column, and NULLS FIRST / LAST.",
    python: "All rows are correct but in the wrong order. Check sort_values: columns, ascending=, the tie-breaker column, and na_position.",
  },
  column_null_zero: {
    sql: "Column `{col}` shows NULL where 0 is expected (or the opposite). An aggregate over no rows returns NULL: wrap it with COALESCE(..., 0), or count with COUNT(col).",
    python: "Column `{col}` shows NaN where 0 is expected (or the opposite). After a merge or reindex, fill gaps with fillna(0); count rows with size() or count() as the task asks.",
  },
  column_null: {
    sql: "Column `{col}` has NULL values where a value is expected (or the opposite). Check LEFT JOIN matches and how NULLs are handled.",
    python: "Column `{col}` has NaN where a value is expected (or the opposite). Check the merge keys and how= option, and how missing values are filled or dropped.",
  },
  column_rounding: {
    sql: "Column `{col}` is off by a rounding difference. Check ROUND(x, n) and avoid integer division (use 100.0 * a / b, or cast to numeric).",
    python: "Column `{col}` is off by a rounding difference. Check round(n), and round after aggregating, not before (or the opposite, as the task says).",
  },
  column_sign: { sql: "Column `{col}` has the right size but the wrong sign: the subtraction is probably reversed." },
  column_number: {
    sql: "Column `{col}` has different numbers. Re-check which rows are included in the calculation (filters, JOIN conditions, status values) and the aggregate you use.",
    python: "Column `{col}` has different numbers. Re-check which rows are included (masks, merge keys, status values) and the aggregation (sum / mean / nunique / count).",
  },
  column_text_format: {
    sql: "Column `{col}` differs only in letter case or spaces. Use TRIM / LOWER / INITCAP as the task asks.",
    python: "Column `{col}` differs only in letter case or spaces. Use .str.strip() / .str.lower() / .str.title() as the task asks.",
  },
  column_text: {
    sql: "Column `{col}` has different text values. Check the mapping / CASE WHEN labels and the source column.",
    python: "Column `{col}` has different text values. Check the map() / np.select labels and the source column.",
  },
  column_other: {
    sql: "Column `{col}` has values of a different type than expected. Check casts (::date, ::numeric, ::text).",
    python: "Column `{col}` has values of a different type than expected. Check astype(...), pd.to_datetime and dt.strftime.",
  },
  draft_same: {
    sql: "Your result is still identical to the AI draft, so its main mistake is not fixed yet. Compare each column with the example output: the column that differs shows which line of the query to read again.",
  },
  values: { sql: "Some values differ from the expected output. Compare your output with the example row by row." },
};

const VI: Table = {
  hidden_edge_cases: {
    sql: "Câu truy vấn đạt Test case 1-3 nhưng chưa đạt test ẩn (dữ liệu mới, không công khai). Kiểm tra xem bạn có hard-code giá trị từ dữ liệu công khai không, rồi rà soát các edge case:",
    python: "Code đạt Test case 1-3 nhưng chưa đạt test ẩn (dữ liệu mới, không công khai). Kiểm tra xem bạn có hard-code giá trị từ dữ liệu công khai không, rồi rà soát các edge case:",
  },
  nulls: {
    sql: "Giá trị NULL: COUNT(col) khác COUNT(*), NOT IN gặp NULL, NULL trong điều kiện WHERE / JOIN.",
    python: "Giá trị thiếu: NaN trong sum / mean / count (count() bỏ qua NaN, size() thì không), so sánh với NaN luôn ra False, khóa merge có NaN.",
  },
  ties_boundaries: {
    sql: "Giá trị bằng nhau và giá trị biên: >= khác >, BETWEEN lấy cả hai đầu, RANK khác ROW_NUMBER.",
    python: "Giá trị bằng nhau và giá trị biên: >= khác >, between(..., inclusive=...), rank(method='min' / 'dense' / 'first').",
  },
  empty_groups: {
    sql: "Nhóm hoặc dòng không có dữ liệu khớp: dùng LEFT JOIN + COALESCE(..., 0) thay cho INNER JOIN.",
    python: "Nhóm hoặc dòng không có dữ liệu khớp: merge(how='left') + fillna(0), hoặc reindex đủ mọi nhóm.",
  },
  hardcoding: { sql: "Không hard-code các giá trị (id, ngày, tên) nhìn thấy trong dữ liệu mẫu." },
  column_order: {
    sql: "Đúng cột nhưng sai thứ tự. Thứ tự đúng: {cols}.",
    python: "Đúng cột nhưng sai thứ tự. Thứ tự đúng: {cols}. Chọn lại bằng df[[...]].",
  },
  columns: {
    sql: "Kiểm tra các cột kết quả ({detail}). Dùng đúng tên và thứ tự cột như bảng Output, đặt alias bằng AS khi cần.",
    python: "Kiểm tra các cột kết quả ({detail}). Dùng đúng tên và thứ tự cột như bảng Output: rename(columns=...), df[[...]], và reset_index() để khóa nhóm thành cột.",
  },
  duplicates: {
    sql: "Kết quả bị trùng dòng ({n_act} dòng, cần {n_exp}). JOIN có thể nhân dòng, hoặc thiếu DISTINCT / GROUP BY.",
    python: "Kết quả bị trùng dòng ({n_act} dòng, cần {n_exp}). merge có thể nhân dòng (khóa bị trùng), hoặc thiếu drop_duplicates() / groupby.",
  },
  extra_rows: {
    sql: "Kết quả nhiều dòng hơn mong đợi ({n_act} so với {n_exp}). Có thể thiếu điều kiện lọc hoặc lọc quá lỏng (status, ngày, NULL), hoặc dùng UNION ALL khi cần bỏ trùng.",
    python: "Kết quả nhiều dòng hơn mong đợi ({n_act} so với {n_exp}). Có thể thiếu điều kiện lọc hoặc lọc quá lỏng (mask, ngày, NaN), hoặc concat còn giữ dòng trùng.",
  },
  no_rows: {
    sql: "Câu truy vấn không trả về dòng nào. Có điều kiện không bao giờ đúng: kiểm tra `= NULL` (dùng IS NULL), NOT IN gặp NULL, hoặc điều kiện lọc đặt sai phía của LEFT JOIN.",
    python: "Kết quả rỗng. Có mask không bao giờ True: kiểm tra giá trị thiếu bằng isna(), chú ý chữ hoa / khoảng trắng, và nối điều kiện bằng & và | (có ngoặc).",
  },
  missing_rows: {
    sql: "Kết quả ít dòng hơn mong đợi ({n_act} so với {n_exp}). Điều kiện lọc có thể quá chặt (> và >=, biên BETWEEN), INNER JOIN làm mất dòng không khớp (dùng LEFT JOIN?), hoặc WHERE loại mất NULL.",
    python: "Kết quả ít dòng hơn mong đợi ({n_act} so với {n_exp}). Điều kiện lọc có thể quá chặt (> và >=), merge(how='inner') làm mất dòng không khớp (how='left'?), groupby bỏ khóa NaN (dropna=False), hoặc dropna() xóa mất dòng.",
  },
  values_too: { sql: "Một số dòng bạn trả về còn sai cả giá trị." },
  order: {
    sql: "Các dòng đều đúng nhưng sai thứ tự. Kiểm tra ORDER BY: cột, ASC/DESC, cột phụ khi bằng nhau, và NULLS FIRST / LAST.",
    python: "Các dòng đều đúng nhưng sai thứ tự. Kiểm tra sort_values: cột, ascending=, cột phụ khi bằng nhau, và na_position.",
  },
  column_null_zero: {
    sql: "Cột `{col}` ra NULL ở chỗ cần 0 (hoặc ngược lại). Hàm tổng hợp trên tập rỗng trả về NULL: bọc bằng COALESCE(..., 0), hoặc đếm bằng COUNT(col).",
    python: "Cột `{col}` ra NaN ở chỗ cần 0 (hoặc ngược lại). Sau merge hoặc reindex, điền bằng fillna(0); đếm dòng bằng size() hoặc count() theo yêu cầu đề.",
  },
  column_null: {
    sql: "Cột `{col}` có NULL ở chỗ cần giá trị (hoặc ngược lại). Kiểm tra các dòng khớp của LEFT JOIN và cách xử lý NULL.",
    python: "Cột `{col}` có NaN ở chỗ cần giá trị (hoặc ngược lại). Kiểm tra khóa merge, tham số how= và cách điền / bỏ giá trị thiếu.",
  },
  column_rounding: {
    sql: "Cột `{col}` lệch do làm tròn. Kiểm tra ROUND(x, n) và tránh phép chia số nguyên (dùng 100.0 * a / b, hoặc ép sang numeric).",
    python: "Cột `{col}` lệch do làm tròn. Kiểm tra round(n), và làm tròn sau khi tổng hợp chứ không phải trước (hoặc ngược lại, theo đề).",
  },
  column_sign: { sql: "Cột `{col}` đúng độ lớn nhưng sai dấu: có lẽ phép trừ bị đảo ngược." },
  column_number: {
    sql: "Cột `{col}` sai số liệu. Kiểm tra lại những dòng được tính (điều kiện lọc, điều kiện JOIN, giá trị status) và hàm tổng hợp đang dùng.",
    python: "Cột `{col}` sai số liệu. Kiểm tra lại những dòng được tính (mask, khóa merge, giá trị status) và phép tổng hợp (sum / mean / nunique / count).",
  },
  column_text_format: {
    sql: "Cột `{col}` chỉ khác chữ hoa / thường hoặc khoảng trắng. Dùng TRIM / LOWER / INITCAP theo yêu cầu đề.",
    python: "Cột `{col}` chỉ khác chữ hoa / thường hoặc khoảng trắng. Dùng .str.strip() / .str.lower() / .str.title() theo yêu cầu đề.",
  },
  column_text: {
    sql: "Cột `{col}` sai giá trị chữ. Kiểm tra nhãn trong CASE WHEN / bảng ánh xạ và cột nguồn.",
    python: "Cột `{col}` sai giá trị chữ. Kiểm tra nhãn trong map() / np.select và cột nguồn.",
  },
  column_other: {
    sql: "Cột `{col}` có kiểu dữ liệu khác mong đợi. Kiểm tra phép ép kiểu (::date, ::numeric, ::text).",
    python: "Cột `{col}` có kiểu dữ liệu khác mong đợi. Kiểm tra astype(...), pd.to_datetime và dt.strftime.",
  },
  draft_same: {
    sql: "Kết quả vẫn giống hệt bản nháp của AI, tức là lỗi chính chưa được sửa. Hãy so từng cột với kết quả mẫu: cột nào lệch thì đọc lại dòng code tính ra cột đó.",
  },
  values: { sql: "Một số giá trị khác kết quả mong đợi. So sánh kết quả của bạn với ví dụ từng dòng một." },
};

// Excel variants (formulas on the web sheet). Mirror of grader/diagnose.py _EXCEL_MESSAGES.
const EXCEL_EN: Record<string, string> = {
  hidden_edge_cases:
    "Your formulas pass Test cases 1-3 but fail the hidden check (new, private data). Make sure nothing is typed in by hand from the sample data, then check the edge cases:",
  nulls: 'Blank cells: COUNT skips text and blanks, COUNTA counts text, AVERAGE ignores blanks; compare with "" to test for an empty cell.',
  ties_boundaries: 'Ties and boundaries: ">=" vs ">" in criteria, both ends of a date range, equal values.',
  empty_groups: "Groups with no rows: SUMIFS / COUNTIFS return 0, AVERAGEIFS returns #DIV/0! (wrap it with IFERROR).",
  hardcoding: "Do not type values (totals, names, dates) seen in the sample data: reference the data sheets.",
  column_order: "Right columns, wrong order. Expected order: {cols}.",
  columns: "Check the answer columns ({detail}).",
  duplicates: "Your answer has duplicate rows ({n_act} rows, {n_exp} expected). Use UNIQUE or check the criteria.",
  extra_rows: "Your answer has more rows than expected ({n_act} vs {n_exp}). A criterion may be missing or too loose.",
  no_rows: "Your answer is empty. Fill the highlighted cells with formulas (they start with =).",
  missing_rows:
    "Your answer has fewer rows than expected ({n_act} vs {n_exp}). Fill every highlighted row, or loosen a criterion that is too strict.",
  values_too: "Some of the rows you return also have different values.",
  order: "All rows are correct but in the wrong order. Check the sort column, ascending / descending and ties.",
  column_null_zero: 'Column `{col}` is blank where 0 is expected (or the opposite). Check IF(..., "", 0) and cells left empty.',
  column_null:
    "Column `{col}` has blank cells where a value is expected (or the opposite). Check that every highlighted cell has a formula and lookups find a match.",
  column_rounding: "Column `{col}` is off by a rounding difference. Use ROUND(x, n) as the task asks, on the final result.",
  column_sign: "Column `{col}` has the right size but the wrong sign: the subtraction is probably reversed.",
  column_number:
    "Column `{col}` has different numbers. Re-check the ranges ($ anchors when you fill down), the criteria and the function you use.",
  column_text_format: "Column `{col}` differs only in letter case or spaces. Use TRIM / UPPER / LOWER / PROPER as the task asks.",
  column_text: "Column `{col}` has different text values. Check the IF / IFS labels (exact spelling) and the source column.",
  column_other:
    "Column `{col}` has values of a different type than expected (number vs text, or an error like #N/A / #DIV/0!).",
  values: "Some values differ from the expected output. Compare your answer with the example cell by cell.",
};

const EXCEL_VI: Record<string, string> = {
  hidden_edge_cases:
    "Công thức của bạn đạt Test case 1-3 nhưng chưa đạt test ẩn (dữ liệu mới, không công khai). Đảm bảo không gõ tay (hard-code) giá trị nào lấy từ dữ liệu mẫu, rồi rà soát các edge case:",
  nulls: 'Ô trống: COUNT bỏ qua chữ và ô trống, COUNTA đếm cả chữ, AVERAGE bỏ qua ô trống; so sánh với "" để kiểm tra ô rỗng.',
  ties_boundaries: 'Giá trị bằng nhau và giá trị biên: ">=" khác ">" trong điều kiện, hai đầu của khoảng ngày, các giá trị bằng nhau.',
  empty_groups: "Nhóm không có dòng nào: SUMIFS / COUNTIFS trả về 0, AVERAGEIFS trả về #DIV/0! (bọc bằng IFERROR).",
  hardcoding: "Không gõ tay (hard-code) giá trị (tổng, tên, ngày) nhìn thấy trong dữ liệu mẫu: hãy tham chiếu tới các sheet dữ liệu.",
  column_order: "Đúng cột nhưng sai thứ tự. Thứ tự đúng: {cols}.",
  columns: "Kiểm tra các cột của bảng đáp án ({detail}).",
  duplicates: "Đáp án bị trùng dòng ({n_act} dòng, cần {n_exp}). Dùng UNIQUE hoặc kiểm tra lại điều kiện.",
  extra_rows: "Đáp án nhiều dòng hơn mong đợi ({n_act} so với {n_exp}). Có thể thiếu điều kiện hoặc điều kiện quá lỏng.",
  no_rows: "Đáp án đang trống. Điền công thức (bắt đầu bằng =) vào các ô được tô màu.",
  missing_rows: "Đáp án ít dòng hơn mong đợi ({n_act} so với {n_exp}). Điền đủ mọi dòng được tô màu, hoặc nới điều kiện đang quá chặt.",
  values_too: "Một số dòng bạn trả về còn sai cả giá trị.",
  order: "Các dòng đều đúng nhưng sai thứ tự. Kiểm tra cột sắp xếp, chiều tăng / giảm và các giá trị bằng nhau.",
  column_null_zero: 'Cột `{col}` để trống ở chỗ cần 0 (hoặc ngược lại). Kiểm tra IF(..., "", 0) và các ô bị bỏ trống.',
  column_null: "Cột `{col}` có ô trống ở chỗ cần giá trị (hoặc ngược lại). Kiểm tra mọi ô tô màu đã có công thức và phép tra cứu tìm thấy giá trị.",
  column_rounding: "Cột `{col}` lệch do làm tròn. Dùng ROUND(x, n) theo yêu cầu đề, áp dụng cho kết quả cuối cùng.",
  column_sign: "Cột `{col}` đúng độ lớn nhưng sai dấu: có lẽ phép trừ bị đảo ngược.",
  column_number: "Cột `{col}` sai số liệu. Kiểm tra lại vùng tham chiếu (cố định $ khi kéo công thức), điều kiện và hàm đang dùng.",
  column_text_format: "Cột `{col}` chỉ khác chữ hoa / thường hoặc khoảng trắng. Dùng TRIM / UPPER / LOWER / PROPER theo yêu cầu đề.",
  column_text: "Cột `{col}` sai giá trị chữ. Kiểm tra nhãn trong IF / IFS (đúng chính tả) và cột nguồn.",
  column_other: "Cột `{col}` có kiểu giá trị khác mong đợi (số và chữ, hoặc lỗi như #N/A / #DIV/0!).",
  values: "Một số giá trị khác kết quả mong đợi. So sánh đáp án của bạn với ví dụ từng ô một.",
};

function detail(params: Record<string, string>, lang: Lang): string {
  const parts: string[] = [];
  const list = (s: string) =>
    s
      .split(", ")
      .filter(Boolean)
      .map((c) => `\`${c}\``)
      .join(", ");
  if (params.missing) parts.push(`${lang === "vi" ? "thiếu" : "missing"} ${list(params.missing)}`);
  if (params.extra) parts.push(`${lang === "vi" ? "thừa" : "unexpected"} ${list(params.extra)}`);
  if (parts.length) return parts.join("; ");
  return lang === "vi"
    ? `cần ${params.n_exp ?? "?"} cột, bạn có ${params.n_act ?? "?"}`
    : `expected ${params.n_exp ?? "?"} columns, got ${params.n_act ?? "?"}`;
}

/** The hint in the learner's language; the worker's English text when the code is unknown. */
// Function problems (python with checker.function): plain lists / dicts advice.
const PYFUNC_EN: Record<string, string> = {
  hidden_edge_cases: "Your function passes Test cases 1-3 but fails the hidden check (new, private data). Make sure nothing is hard-coded from the public data, then check the edge cases:",
  nulls: "Missing values: an argument may contain None. Skip it or treat it as the task says before adding, comparing or calling string methods.",
  ties_boundaries: "Ties and boundaries: >= vs >, the first / last item, and what happens when two values are equal.",
  empty_groups: "Empty input: an empty list, a group with no items, or a division by zero. Return what the task asks for in that case.",
  hardcoding: "Do not hardcode values (names, totals, positions) seen in the sample data.",
  column_order: "Right keys, wrong order. Expected order: {cols}. Build the dict / tuple in that order.",
  columns: "Check what you return ({detail}). Use the exact keys, or the exact shape (a number, a list, a dict) the task asks for.",
  duplicates: "Your result has duplicate items ({n_act} items, {n_exp} expected). An item may be added twice, or a set / an `if x not in ...` check is missing.",
  extra_rows: "Your result has more items than expected ({n_act} vs {n_exp}). A condition may be missing or too loose.",
  no_rows: "Your function returns an empty result. Check the conditions (== vs in, letter case, spaces) and that you append inside the loop.",
  missing_rows: "Your result has fewer items than expected ({n_act} vs {n_exp}). A condition may be too strict (> vs >=), or the loop stops early (break / return inside the loop).",
  values_too: "Some of the items you return also have different values.",
  order: "All items are correct but in the wrong order. Check sorted(..., key=..., reverse=...) and the tie-breaker.",
  column_null_zero: "`{col}` is None where 0 is expected (or the opposite). Start counters and totals at 0.",
  column_null: "`{col}` is None where a value is expected (or the opposite). Check that every path of your function returns a value.",
  column_rounding: "`{col}` is off by a rounding difference. Use round(x, n) as the task asks, on the final result.",
  column_sign: "`{col}` has the right size but the wrong sign: the subtraction is probably reversed.",
  column_number: "`{col}` has different numbers. Re-check which items are included and the formula.",
  column_text_format: "`{col}` differs only in letter case or spaces. Use .strip() / .lower() / .title() as the task asks.",
  column_text: "`{col}` has different text values. Check the exact labels the task asks for.",
  column_other: "`{col}` has a value of a different type than expected: a number vs text (\"155\" is not 155), or True/False vs text. Convert with int(), float() or str().",
  values: "Some values differ from the expected output. Compare your result with the example item by item.",
};

const PYFUNC_VI: Record<string, string> = {
  hidden_edge_cases: "Hàm đạt Test case 1-3 nhưng chưa đạt test ẩn (dữ liệu mới, không công khai). Kiểm tra xem bạn có hard-code giá trị từ dữ liệu công khai không, rồi rà soát các edge case:",
  nulls: "Giá trị thiếu: đối số có thể chứa None. Bỏ qua hoặc xử lý theo đề trước khi cộng, so sánh hay gọi phương thức chuỗi.",
  ties_boundaries: "Edge case: >= hay >, phần tử đầu / cuối, và khi hai giá trị bằng nhau.",
  empty_groups: "Đầu vào rỗng: list rỗng, nhóm không có phần tử, hoặc chia cho 0. Trả về đúng giá trị đề yêu cầu cho trường hợp đó.",
  hardcoding: "Không hard-code giá trị (tên, tổng, vị trí) thấy trong dữ liệu mẫu.",
  column_order: "Đúng các khóa nhưng sai thứ tự. Thứ tự đúng: {cols}. Tạo dict / tuple theo đúng thứ tự đó.",
  columns: "Kiểm tra giá trị trả về ({detail}). Dùng đúng các khóa, hoặc đúng dạng (một số, một list, một dict) mà đề yêu cầu.",
  duplicates: "Kết quả có phần tử trùng ({n_act} phần tử, cần {n_exp}). Có thể một phần tử bị thêm hai lần, hoặc thiếu set / phép kiểm tra `if x not in ...`.",
  extra_rows: "Kết quả có nhiều phần tử hơn cần ({n_act} so với {n_exp}). Có thể thiếu điều kiện hoặc điều kiện quá lỏng.",
  no_rows: "Hàm trả về kết quả rỗng. Kiểm tra điều kiện (== hay in, chữ hoa thường, khoảng trắng) và việc append nằm trong vòng lặp.",
  missing_rows: "Kết quả có ít phần tử hơn cần ({n_act} so với {n_exp}). Điều kiện có thể quá chặt (> hay >=), hoặc vòng lặp dừng sớm (break / return nằm trong vòng lặp).",
  values_too: "Một số phần tử bạn trả về cũng có giá trị khác.",
  order: "Các phần tử đều đúng nhưng sai thứ tự. Kiểm tra sorted(..., key=..., reverse=...) và tiêu chí phụ khi bằng nhau.",
  column_null_zero: "`{col}` là None ở chỗ cần 0 (hoặc ngược lại). Khởi tạo biến đếm và biến tổng bằng 0.",
  column_null: "`{col}` là None ở chỗ cần có giá trị (hoặc ngược lại). Kiểm tra mọi nhánh của hàm đều có return.",
  column_rounding: "`{col}` lệch do làm tròn. Dùng round(x, n) như đề yêu cầu, trên kết quả cuối.",
  column_sign: "`{col}` đúng độ lớn nhưng sai dấu: phép trừ có thể bị đảo.",
  column_number: "`{col}` có số khác. Kiểm tra lại phần tử nào được tính và công thức.",
  column_text_format: "`{col}` chỉ khác chữ hoa thường hoặc khoảng trắng. Dùng .strip() / .lower() / .title() như đề yêu cầu.",
  column_text: "`{col}` có chữ khác. Kiểm tra đúng các nhãn đề yêu cầu.",
  column_other: "`{col}` có kiểu khác với yêu cầu: số hay chữ (\"155\" không phải 155), hoặc True/False hay chữ. Chuyển kiểu bằng int(), float() hoặc str().",
  values: "Một số giá trị khác với kết quả mong đợi. So sánh kết quả của bạn với ví dụ từng phần tử.",
};


// Git problems (grader/diagnose.py _GIT_MESSAGES + GIT_CHECK_HINTS): {col} = the repository check column.
const GIT_EN: Record<string, string> = {
  hidden_edge_cases: "Your commands pass Test cases 1-3 but fail the hidden check (a different starting repository). Make sure the commands do not depend on details of the public repositories, then check:",
  nulls: "Commands that only work on one history: use the branch names given in the task, not commit hashes or messages copied from Test case 1.",
  ties_boundaries: "Fast-forward vs merge commit: `git merge --no-ff` always creates a merge commit; plain `git merge` may fast-forward.",
  empty_groups: "Nothing to commit: check `git status` before committing, and stage every file the task names.",
  hardcoding: "Do not recreate the expected state by hand (new commits with the same messages): use the git command the task practises.",
  git_head: "`{col}`: you end on a different branch. Check git switch / git checkout, and where the task wants you to finish.",
  git_branches: "`{col}`: the list of branches differs. Create (git branch / git switch -c), rename (git branch -m) or delete (git branch -d) branches as asked.",
  git_tags: "`{col}`: the tags differ. Check git tag <name> (and the commit it points to).",
  git_status: "`{col}`: the working tree is not in the expected state. Check what is still modified, staged or untracked (git add, git commit, git restore, git rm --cached).",
  git_stash: "`{col}`: the number of stash entries differs. Check git stash push / git stash pop / git stash drop.",
  git_worktree: "`{col}`: files in the working folder differ (names or content). Check the file commands and conflict resolution.",
  git_file: "`{col}`: this file has different content (or is missing). Re-check how you edited it or resolved its conflict.",
  git_log: "`{col}`: the commits on this branch differ (messages, order, number). Check commit messages, and whether you merged, rebased, reset or reverted as asked.",
  git_files: "`{col}`: the committed files differ. Check what you staged before each commit (git add) and what you removed.",
  git_parents: "`{col}`: the type of the last commit differs: a merge commit has 2 parents. Check git merge --no-ff vs fast-forward or rebase.",
  git_merged: "`{col}`: the set of branches merged into this one differs. Check which branch you merged and from where.",
  git_remote: "`{col}`: origin does not have the expected commits on this branch. Check git push (and that you committed first).",
  git_upstream: "`{col}`: the upstream (tracking branch) differs. Use git push -u origin <branch> or git branch --set-upstream-to.",
  git_config: "`{col}`: this setting differs. Check git config <key> <value> (without --global).",
  values: "The repository state differs from the expected one. Compare your result with the expected state of Test case 1.",
};

const GIT_VI: Record<string, string> = {
  hidden_edge_cases: "Các lệnh đạt Test case 1-3 nhưng chưa đạt test ẩn (repository xuất phát khác). Đảm bảo các lệnh không phụ thuộc vào chi tiết của repository công khai, rồi kiểm tra:",
  nulls: "Lệnh chỉ đúng với một lịch sử cụ thể: dùng tên nhánh đề bài cho, không chép commit hash hay commit message từ Test case 1.",
  ties_boundaries: "Fast-forward hay merge commit: `git merge --no-ff` luôn tạo merge commit; `git merge` thường có thể chỉ fast-forward.",
  empty_groups: "Không có gì để commit: kiểm tra `git status` trước khi commit, và stage đủ mọi file đề bài nêu.",
  hardcoding: "Đừng tự tạo lại trạng thái mong đợi bằng tay (commit mới với message giống hệt): dùng đúng lệnh git mà bài đang luyện.",
  git_head: "`{col}`: bạn đang đứng ở một nhánh khác. Kiểm tra git switch / git checkout và nhánh đề bài muốn bạn dừng lại.",
  git_branches: "`{col}`: danh sách nhánh khác yêu cầu. Tạo (git branch / git switch -c), đổi tên (git branch -m) hoặc xóa (git branch -d) nhánh theo đề.",
  git_tags: "`{col}`: tag khác yêu cầu. Kiểm tra git tag <tên> (và commit mà tag trỏ tới).",
  git_status: "`{col}`: working tree chưa đúng trạng thái mong đợi. Kiểm tra file nào còn modified, staged hoặc untracked (git add, git commit, git restore, git rm --cached).",
  git_stash: "`{col}`: số mục trong stash khác yêu cầu. Kiểm tra git stash push / git stash pop / git stash drop.",
  git_worktree: "`{col}`: file trong thư mục làm việc khác yêu cầu (tên hoặc nội dung). Kiểm tra các lệnh với file và cách xử lý conflict.",
  git_file: "`{col}`: file này có nội dung khác (hoặc không tồn tại). Kiểm tra lại cách bạn sửa file hoặc xử lý conflict.",
  git_log: "`{col}`: các commit trên nhánh này khác yêu cầu (message, thứ tự, số lượng). Kiểm tra commit message, và bạn đã merge, rebase, reset hay revert đúng như đề chưa.",
  git_files: "`{col}`: các file đã commit khác yêu cầu. Kiểm tra những gì bạn đã stage trước mỗi commit (git add) và những gì đã xóa.",
  git_parents: "`{col}`: loại commit cuối cùng khác yêu cầu: merge commit có 2 parent. Kiểm tra git merge --no-ff so với fast-forward hoặc rebase.",
  git_merged: "`{col}`: tập các nhánh đã được merge vào nhánh này khác yêu cầu. Kiểm tra bạn merge nhánh nào và từ nhánh nào.",
  git_remote: "`{col}`: origin chưa có đúng các commit mong đợi trên nhánh này. Kiểm tra git push (và đã commit trước khi push chưa).",
  git_upstream: "`{col}`: upstream (nhánh theo dõi) khác yêu cầu. Dùng git push -u origin <nhánh> hoặc git branch --set-upstream-to.",
  git_config: "`{col}`: thiết lập này khác yêu cầu. Kiểm tra git config <key> <value> (không dùng --global).",
  values: "Trạng thái repository khác với mong đợi. So sánh kết quả của bạn với trạng thái mong đợi của Test case 1.",
};

export type HintFlavor = "sql" | "python" | "excel" | "pyfunc" | "git" | "pbi"; // pbi never gets a diagnosis (no visible test)

export function renderHint(hint: DiagnosisHint, lang: Lang, problemType: HintFlavor): string {
  const variant = (lang === "vi" ? VI : EN)[hint.code];
  const excel =
    problemType === "excel"
      ? (lang === "vi" ? EXCEL_VI : EXCEL_EN)[hint.code]
      : problemType === "pyfunc"
        ? (lang === "vi" ? PYFUNC_VI : PYFUNC_EN)[hint.code]
        : problemType === "git"
          ? (lang === "vi" ? GIT_VI : GIT_EN)[hint.code]
          : undefined;
  if (!variant && !excel) return hint.message;
  const template = excel ?? ((problemType === "python" && variant.python) || variant.sql);
  const params: Record<string, string> = { ...(hint.params ?? {}) };
  if (hint.code === "columns") params.detail = detail(params, lang);
  return template.replace(/\{(\w+)\}/g, (m, k: string) => params[k] ?? m);
}
