// apps/web/src/lib/sheet/functionHelp.ts
// One-line help for the Excel functions used in the course (Solution tab chips). Syntax is the Excel syntax.
import type { Lang } from "@/lib/lang";

type Help = { syntax: string; en: string; vi: string };

export const FUNCTION_HELP: Record<string, Help> = {
  SUM: { syntax: "SUM(range)", en: "Adds the numbers of a range.", vi: "Cộng các số trong vùng." },
  AVERAGE: { syntax: "AVERAGE(range)", en: "Mean of the numbers (blank cells ignored).", vi: "Trung bình các số (bỏ qua ô trống)." },
  MIN: { syntax: "MIN(range)", en: "Smallest number.", vi: "Số nhỏ nhất." },
  MAX: { syntax: "MAX(range)", en: "Largest number.", vi: "Số lớn nhất." },
  MEDIAN: { syntax: "MEDIAN(range)", en: "Middle value of the numbers.", vi: "Giá trị ở giữa (trung vị)." },
  COUNT: { syntax: "COUNT(range)", en: "Counts cells that hold numbers.", vi: "Đếm ô chứa số." },
  COUNTA: { syntax: "COUNTA(range)", en: "Counts non-empty cells.", vi: "Đếm ô không trống." },
  COUNTBLANK: { syntax: "COUNTBLANK(range)", en: "Counts empty cells.", vi: "Đếm ô trống." },
  ROUND: { syntax: "ROUND(number, digits)", en: "Rounds half away from zero to the given decimals.", vi: "Làm tròn tới số chữ số thập phân cho trước." },
  ROUNDUP: { syntax: "ROUNDUP(number, digits)", en: "Rounds away from zero.", vi: "Làm tròn lên (xa số 0)." },
  ROUNDDOWN: { syntax: "ROUNDDOWN(number, digits)", en: "Rounds toward zero.", vi: "Làm tròn xuống (về phía số 0)." },
  ABS: { syntax: "ABS(number)", en: "Absolute value.", vi: "Giá trị tuyệt đối." },
  IF: { syntax: "IF(test, value_if_true, value_if_false)", en: "Returns one of two values depending on a test.", vi: "Trả về 1 trong 2 giá trị tùy điều kiện." },
  IFS: { syntax: "IFS(test1, value1, test2, value2, …)", en: "First value whose test is TRUE (tests are read in order).", vi: "Giá trị của điều kiện TRUE đầu tiên (xét theo thứ tự)." },
  SWITCH: { syntax: "SWITCH(expr, value1, result1, …, [default])", en: "Matches one expression against a list of exact values.", vi: "So 1 biểu thức với danh sách giá trị chính xác." },
  AND: { syntax: "AND(test1, test2, …)", en: "TRUE when every test is TRUE.", vi: "TRUE khi mọi điều kiện đều TRUE." },
  OR: { syntax: "OR(test1, test2, …)", en: "TRUE when at least one test is TRUE.", vi: "TRUE khi có ít nhất 1 điều kiện TRUE." },
  NOT: { syntax: "NOT(test)", en: "Reverses TRUE / FALSE.", vi: "Đảo TRUE / FALSE." },
  IFERROR: { syntax: "IFERROR(value, value_if_error)", en: "Replaces any error with another value.", vi: "Thay mọi lỗi bằng giá trị khác." },
  IFNA: { syntax: "IFNA(value, value_if_na)", en: "Replaces only #N/A (not found) with another value.", vi: "Chỉ thay lỗi #N/A (không tìm thấy)." },
  ISBLANK: { syntax: "ISBLANK(cell)", en: "TRUE when the cell is empty.", vi: "TRUE khi ô trống." },
  ISNUMBER: { syntax: "ISNUMBER(value)", en: "TRUE when the value is a number.", vi: "TRUE khi giá trị là số." },
  SUMIF: { syntax: "SUMIF(range, criteria, [sum_range])", en: "Sum of the rows matching one condition.", vi: "Tổng các dòng thỏa 1 điều kiện." },
  SUMIFS: { syntax: "SUMIFS(sum_range, range1, criteria1, …)", en: "Sum of the rows matching every condition.", vi: "Tổng các dòng thỏa mọi điều kiện." },
  COUNTIF: { syntax: "COUNTIF(range, criteria)", en: "Counts the rows matching one condition.", vi: "Đếm dòng thỏa 1 điều kiện." },
  COUNTIFS: { syntax: "COUNTIFS(range1, criteria1, …)", en: "Counts the rows matching every condition.", vi: "Đếm dòng thỏa mọi điều kiện." },
  AVERAGEIF: { syntax: "AVERAGEIF(range, criteria, [avg_range])", en: "Average of the rows matching one condition.", vi: "Trung bình các dòng thỏa 1 điều kiện." },
  AVERAGEIFS: { syntax: "AVERAGEIFS(avg_range, range1, criteria1, …)", en: "Average of the rows matching every condition.", vi: "Trung bình các dòng thỏa mọi điều kiện." },
  MAXIFS: { syntax: "MAXIFS(max_range, range1, criteria1, …)", en: "Largest value among matching rows.", vi: "Giá trị lớn nhất trong các dòng thỏa điều kiện." },
  MINIFS: { syntax: "MINIFS(min_range, range1, criteria1, …)", en: "Smallest value among matching rows.", vi: "Giá trị nhỏ nhất trong các dòng thỏa điều kiện." },
  SUMPRODUCT: { syntax: "SUMPRODUCT(array1, [array2], …)", en: "Multiplies arrays row by row, then adds.", vi: "Nhân các mảng theo từng dòng rồi cộng lại." },
  VLOOKUP: { syntax: "VLOOKUP(key, table, col_index, FALSE)", en: "Finds the key in the first column, returns column n (FALSE = exact).", vi: "Tìm key ở cột đầu, trả về cột thứ n (FALSE = khớp chính xác)." },
  XLOOKUP: { syntax: "XLOOKUP(key, lookup_range, return_range, [if_not_found], [match_mode])", en: "Finds the key and returns the value of the same row of another range.", vi: "Tìm key và trả về giá trị cùng dòng ở vùng khác." },
  INDEX: { syntax: "INDEX(range, row, [col])", en: "Value at a position in a range.", vi: "Giá trị tại vị trí trong vùng." },
  MATCH: { syntax: "MATCH(key, range, 0)", en: "Position of the key in a range (0 = exact).", vi: "Vị trí của key trong vùng (0 = chính xác)." },
  XMATCH: { syntax: "XMATCH(key, range, [match_mode])", en: "Position of the key (exact by default).", vi: "Vị trí của key (mặc định khớp chính xác)." },
  CHOOSE: { syntax: "CHOOSE(index, value1, value2, …)", en: "Picks the n-th value of a list.", vi: "Chọn giá trị thứ n trong danh sách." },
  TRIM: { syntax: "TRIM(text)", en: "Removes leading/trailing spaces and doubles inside.", vi: "Xóa khoảng trắng đầu/cuối và khoảng trắng kép." },
  CLEAN: { syntax: "CLEAN(text)", en: "Removes non-printable characters.", vi: "Xóa ký tự không in được." },
  UPPER: { syntax: "UPPER(text)", en: "UPPER CASE.", vi: "Chuyển chữ HOA." },
  LOWER: { syntax: "LOWER(text)", en: "lower case.", vi: "Chuyển chữ thường." },
  PROPER: { syntax: "PROPER(text)", en: "Capitalises Each Word.", vi: "Viết Hoa Chữ Đầu Mỗi Từ." },
  LEFT: { syntax: "LEFT(text, n)", en: "First n characters.", vi: "n ký tự đầu." },
  RIGHT: { syntax: "RIGHT(text, n)", en: "Last n characters.", vi: "n ký tự cuối." },
  MID: { syntax: "MID(text, start, n)", en: "n characters from a position.", vi: "n ký tự từ vị trí start." },
  LEN: { syntax: "LEN(text)", en: "Number of characters.", vi: "Số ký tự." },
  FIND: { syntax: "FIND(find, text)", en: "Position of a text (case-sensitive).", vi: "Vị trí của chuỗi (phân biệt hoa thường)." },
  SEARCH: { syntax: "SEARCH(find, text)", en: "Position of a text (not case-sensitive).", vi: "Vị trí của chuỗi (không phân biệt hoa thường)." },
  SUBSTITUTE: { syntax: "SUBSTITUTE(text, old, new)", en: "Replaces every occurrence of a text.", vi: "Thay mọi lần xuất hiện của chuỗi." },
  CONCAT: { syntax: "CONCAT(text1, text2, …)", en: "Joins texts.", vi: "Nối chuỗi." },
  TEXTJOIN: { syntax: "TEXTJOIN(delimiter, ignore_empty, range)", en: "Joins texts with a delimiter.", vi: "Nối chuỗi với dấu phân cách." },
  TEXTBEFORE: { syntax: "TEXTBEFORE(text, delimiter)", en: "Text before a delimiter.", vi: "Phần trước dấu phân cách." },
  TEXTAFTER: { syntax: "TEXTAFTER(text, delimiter)", en: "Text after a delimiter.", vi: "Phần sau dấu phân cách." },
  VALUE: { syntax: "VALUE(text)", en: "Converts a number stored as text into a number.", vi: "Đổi số dạng text thành số." },
  TEXT: { syntax: 'TEXT(value, "format")', en: "Formats a number or date as text.", vi: "Định dạng số/ngày thành text." },
  DATE: { syntax: "DATE(year, month, day)", en: "Builds a date.", vi: "Tạo ngày từ năm, tháng, ngày." },
  YEAR: { syntax: "YEAR(date)", en: "Year of a date.", vi: "Năm của ngày." },
  MONTH: { syntax: "MONTH(date)", en: "Month (1-12).", vi: "Tháng (1-12)." },
  DAY: { syntax: "DAY(date)", en: "Day of the month.", vi: "Ngày trong tháng." },
  WEEKDAY: { syntax: "WEEKDAY(date, 2)", en: "Day of the week (type 2: Monday = 1 … Sunday = 7).", vi: "Thứ trong tuần (kiểu 2: Thứ Hai = 1 … CN = 7)." },
  EOMONTH: { syntax: "EOMONTH(date, months)", en: "Last day of the month, n months away.", vi: "Ngày cuối tháng, cách n tháng." },
  EDATE: { syntax: "EDATE(date, months)", en: "Same day n months later.", vi: "Cùng ngày sau n tháng." },
  DATEDIF: { syntax: 'DATEDIF(start, end, "D"|"M"|"Y")', en: "Complete days / months / years between two dates.", vi: "Số ngày / tháng / năm trọn vẹn giữa 2 ngày." },
  NETWORKDAYS: { syntax: "NETWORKDAYS(start, end, [holidays])", en: "Working days (Mon-Fri) between two dates, both included.", vi: "Số ngày làm việc (T2-T6) giữa 2 ngày, tính cả 2 đầu." },
  UNIQUE: { syntax: "UNIQUE(range)", en: "Distinct values, spilled down.", vi: "Danh sách giá trị không trùng, tràn xuống." },
  SORT: { syntax: "SORT(range, [col], [1|-1])", en: "Sorted copy of a range (spills).", vi: "Bản sao đã sắp xếp (tràn)." },
  SORTBY: { syntax: "SORTBY(range, by_range, [1|-1])", en: "Sorts a range by another range (spills).", vi: "Sắp xếp vùng theo vùng khác (tràn)." },
  FILTER: { syntax: "FILTER(range, include, [if_empty])", en: "Rows where the condition is TRUE (spills).", vi: "Các dòng thỏa điều kiện (tràn)." },
  SEQUENCE: { syntax: "SEQUENCE(rows, [cols], [start], [step])", en: "List of numbers (spills).", vi: "Dãy số (tràn)." },
  HSTACK: { syntax: "HSTACK(array1, array2, …)", en: "Puts arrays side by side (columns next to each other).", vi: "Ghép các mảng cạnh nhau theo chiều ngang (cột cạnh cột)." },
  VSTACK: { syntax: "VSTACK(array1, array2, …)", en: "Stacks arrays on top of each other.", vi: "Xếp các mảng chồng lên nhau theo chiều dọc." },
  TAKE: { syntax: "TAKE(array, rows)", en: "First n rows of an array (negative n = last rows).", vi: "n dòng đầu của mảng (n âm = các dòng cuối)." },
  LET: { syntax: "LET(name, value, …, calculation)", en: "Names intermediate results inside one formula.", vi: "Đặt tên cho kết quả trung gian trong 1 công thức." },
  ROWS: { syntax: "ROWS(range)", en: "Number of rows of a range or spill.", vi: "Số dòng của vùng/mảng tràn." },
  LARGE: { syntax: "LARGE(range, k)", en: "k-th largest value.", vi: "Giá trị lớn thứ k." },
  SMALL: { syntax: "SMALL(range, k)", en: "k-th smallest value.", vi: "Giá trị nhỏ thứ k." },
  "RANK.EQ": { syntax: "RANK.EQ(number, range, 0)", en: "Rank in a list (0 = largest first).", vi: "Thứ hạng trong danh sách (0 = lớn nhất hạng 1)." },
};

export function functionHelp(name: string, lang: Lang): { syntax: string; text: string } | null {
  const h = FUNCTION_HELP[name.toUpperCase()];
  return h ? { syntax: h.syntax, text: lang === "vi" ? h.vi : h.en } : null;
}

/** Function names used in a formula, in order of first use. */
export function functionsIn(formulas: string[]): string[] {
  const seen: string[] = [];
  for (const f of formulas) {
    for (const m of f.matchAll(/([A-Z][A-Z0-9.]*)\s*\(/gi)) {
      const name = m[1].toUpperCase();
      if (!seen.includes(name)) seen.push(name);
    }
  }
  return seen;
}
