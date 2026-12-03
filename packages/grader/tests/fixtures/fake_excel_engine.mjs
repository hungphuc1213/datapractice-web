// packages/grader/tests/fixtures/fake_excel_engine.mjs
// Stub of sandboxes/excel/run.mjs for tests/test_excel.py (no Univer): same stdin/stdout contract.
// Formulas are not evaluated: the Answer sheet is echoed. A formula with unbalanced brackets is "invalid".
// When D2 holds "probe", row 2 of the answer gets orders!B2, orders!D2, orders!D4 (checks typed data).
const chunks = [];
process.stdin.on("data", (c) => chunks.push(c));
process.stdin.on("end", () => {
  const job = JSON.parse(Buffer.concat(chunks).toString("utf8"));
  const answer = job.sheets.find((s) => s.name === job.answer_sheet).rows;
  const balanced = (t) => {
    let depth = 0;
    for (const ch of t) {
      if (ch === "(") depth += 1;
      if (ch === ")") depth -= 1;
      if (depth < 0) return false;
    }
    return depth === 0;
  };
  const invalid = job.formula_cells.filter(([r, c]) => !balanced(answer[r][c]));
  if (invalid.length) {
    process.stdout.write(JSON.stringify({ invalid }));
    return;
  }
  if (answer[1] && answer[1][3] === "probe") {
    const orders = job.sheets.find((s) => s.name === "orders").rows;
    answer[1][0] = orders[1][1];
    answer[1][1] = orders[1][3];
    answer[1][2] = orders[3][3];
  }
  const [r1, c1, r2, c2] = job.target;
  const values = [];
  for (let r = r1; r <= r2; r += 1) {
    const row = [];
    for (let c = c1; c <= c2; c += 1) row.push(answer[r] === undefined ? null : (answer[r][c] ?? null));
    values.push(row);
  }
  process.stdout.write(JSON.stringify({ values }));
});
