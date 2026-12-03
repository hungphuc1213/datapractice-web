// apps/web/src/lib/i18n-tests.ts
// Plain-language reason of one test result (grader.explain code + params) in EN / VI.
// The params never contain test data (only column names and a direction), so this is shown for
// hidden tests too.
import type { ProblemType, TestReason, Verdict } from "./api/models";
import type { Lang } from "./lang";

const list = (xs: string[] | undefined) => (xs && xs.length ? xs.map((x) => `\`${x}\``).join(", ") : "");

export function renderTestReason(
  verdict: Verdict | null,
  reason: TestReason | null,
  hidden: boolean,
  lang: Lang,
  problemType: ProblemType,
): string {
  const vi = lang === "vi";
  const py = problemType === "python";
  const xl = problemType === "excel";
  switch (verdict) {
    case "CE":
      if (xl) {
        return vi
          ? "Có công thức không hợp lệ hoặc ô không được phép sửa, xem thông báo lỗi phía trên."
          : "A formula cannot be parsed or a cell cannot be edited: see the error above.";
      }
      return vi ? "Code không biên dịch / không hợp lệ, xem thông báo lỗi phía trên." : "The code does not compile or is not allowed: see the error above.";
    case "RE":
      return hidden
        ? vi
          ? "Code bị lỗi khi chạy trên bộ dữ liệu này (thông báo lỗi được ẩn vì có thể chứa dữ liệu). Thường do giá trị thiếu, chia cho 0 hoặc nhóm rỗng."
          : "The code raised an error on this dataset (the message is hidden because it could show the data). Usually missing values, a division by zero or an empty group."
        : vi
          ? "Code bị lỗi khi chạy, xem thông báo lỗi phía trên."
          : "The code raised an error: see the message above.";
    case "TLE":
      return vi ? "Chạy quá thời gian cho phép trên bộ dữ liệu này." : "Took longer than the time limit on this dataset.";
    case "MLE":
      return vi ? "Dùng quá bộ nhớ cho phép." : "Used more memory than allowed.";
    case "SE":
      return vi ? "Lỗi hệ thống khi chấm, không phải lỗi của bạn. Hãy thử lại." : "System error while grading, not your fault. Please try again.";
    default:
      break;
  }
  const p = reason?.params ?? {};
  switch (reason?.code) {
    case "required_functions": {
      const fns = list(p.missing);
      return vi
        ? `Giá trị đúng nhưng bài này yêu cầu dùng hàm ${fns}. Viết lại công thức với hàm đó (không gõ tay kết quả).`
        : `The values are right, but this problem asks you to use ${fns}. Rewrite the formula with it (do not type the results).`;
    }
    case "ok":
      return vi
        ? "Khớp với output mong đợi: đúng các cột, đúng số dòng và đúng giá trị."
        : "Matches the expected output: same columns, same number of rows and the same values.";
    case "column_count": {
      const base = vi
        ? `Cần ${p.expected} cột, output của bạn có ${p.got} cột.`
        : `Expected ${p.expected} columns, your output has ${p.got}.`;
      const miss = list(p.missing);
      const extra = list(p.extra);
      return [
        base,
        miss && (vi ? `Thiếu: ${miss}.` : `Missing: ${miss}.`),
        extra && (vi ? `Thừa: ${extra}.` : `Unexpected: ${extra}.`),
      ]
        .filter(Boolean)
        .join(" ");
    }
    case "column_names": {
      const miss = list(p.missing);
      const extra = list(p.extra);
      return vi
        ? `Tên cột chưa đúng. Thiếu: ${miss || "—"}; tên lạ: ${extra || "—"}. Đặt tên cột đúng như đề.`
        : `Column names differ. Missing: ${miss || "—"}; unexpected: ${extra || "—"}. Name the columns exactly as in the statement.`;
    }
    case "column_order":
      return vi ? "Đúng các cột nhưng sai thứ tự cột. Sắp cột theo thứ tự trong đề." : "Right columns, wrong column order. Use the order given in the statement.";
    case "row_count":
      if (xl) {
        return p.direction === "fewer"
          ? vi
            ? "Bảng đáp án ít dòng hơn mong đợi. Kiểm tra đã điền đủ các dòng được tô màu, hoặc điều kiện FILTER quá chặt."
            : "Your answer table has fewer rows than expected. Fill every highlighted row, or check a FILTER condition that is too strict."
          : vi
            ? "Bảng đáp án nhiều dòng hơn mong đợi. Kiểm tra điều kiện lọc quá lỏng hoặc giá trị bị trùng (UNIQUE)."
            : "Your answer table has more rows than expected. Check a condition that is too loose, or duplicates (UNIQUE).";
      }
      if (p.direction === "fewer") {
        return vi
          ? `Output ít dòng hơn mong đợi. Kiểm tra: điều kiện lọc quá chặt, phép nối làm mất dòng (${py ? "dùng how='left'" : "dùng LEFT JOIN"}), hoặc thiếu các nhóm không có dữ liệu.`
          : `Your output has fewer rows than expected. Check: a filter that is too strict, a join that drops rows (${py ? "use how='left'" : "use LEFT JOIN"}), or groups with no data that are missing.`;
      }
      return vi
        ? `Output nhiều dòng hơn mong đợi. Kiểm tra: dòng trùng (phép nối nhân dòng, ${py ? "drop_duplicates" : "DISTINCT"}), điều kiện lọc quá lỏng, hoặc chưa gộp nhóm.`
        : `Your output has more rows than expected. Check: duplicates (a join that multiplies rows, ${py ? "drop_duplicates" : "DISTINCT"}), a filter that is too loose, or rows not grouped.`;
    case "row_order":
      return vi
        ? `Đúng các dòng nhưng sai thứ tự. Kiểm tra lại ${py ? "sort_values (cột, chiều tăng/giảm)" : "ORDER BY (cột, ASC/DESC)"} theo yêu cầu của đề.`
        : `Right rows, wrong order. Check ${py ? "sort_values (columns, ascending)" : "ORDER BY (columns, ASC/DESC)"} against the statement.`;
    case "values": {
      const cols = list(p.columns);
      const hint =
        p.hint === "null_vs_zero"
          ? vi
            ? xl
              ? " Có vẻ nhầm giữa ô trống và 0: giữ đúng như đề yêu cầu."
              : " Có vẻ nhầm giữa giá trị thiếu (NULL/NaN) và 0: giữ đúng như đề yêu cầu."
            : xl
              ? " Looks like blank cells and 0 are mixed up: keep them as the statement asks."
              : " Looks like missing values (NULL/NaN) and 0 are mixed up: keep them as the statement asks."
          : p.hint === "rounding"
            ? vi
              ? " Giá trị gần đúng: kiểm tra cách làm tròn (số chữ số thập phân, làm tròn trước hay sau khi tính)."
              : " The values are close: check the rounding (number of decimals, rounding before or after the calculation)."
            : "";
      return (vi ? `Sai giá trị ở cột ${cols}.` : `Wrong values in column ${cols}.`) + hint;
    }
    case "row_mix":
      if (xl) {
        return vi
          ? "Mỗi cột có đúng các giá trị nhưng bị ghép sai dòng. Kiểm tra công thức tham chiếu đúng ô của cùng dòng (A2 với B2…)."
          : "Each column holds the right values, but they are paired in the wrong rows. Check that each formula refers to its own row (A2 with B2…).";
      }
      return vi
        ? "Mỗi cột có đúng các giá trị nhưng bị ghép sai dòng. Kiểm tra khóa nối / khóa nhóm."
        : "Each column holds the right values, but they are paired in the wrong rows. Check the join / group keys.";
    default:
      return verdict === "AC"
        ? vi
          ? "Khớp với output mong đợi."
          : "Matches the expected output."
        : vi
          ? "Output chưa khớp với output mong đợi."
          : "The output does not match the expected output.";
  }
}
