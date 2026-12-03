// sandboxes/excel/run.mjs
// Excel engine (architecture §7, decision 2026-11-18): evaluate one workbook with Univer's formula engine
// (headless, Node.js) and print the target range. The web sheet (apps/web, Univer UI) uses the same engine,
// so the live preview computes exactly what is graded.
//
// Called by grader.runners.excel (Python) — in the sandbox (`grader-run --type excel`) and, for trusted author
// solutions, in the tools/worker image. Contract (stdin -> stdout, UTF-8 JSON):
//   in : { sheets: [{ name, rows: [[...], ...] }], answer_sheet, target: [r1, c1, r2, c2],
//          formula_cells: [[r, c], ...] }            (0-based rows/cols on the answer sheet)
//   out: { invalid: [[r, c], ...] }                   formulas that do not parse (=> CE), or
//        { values: [[cell, ...], ...] }               target range; cell = number | string | boolean | null
//                                                     | { error: "#DIV/0!" }
// Exit code != 0 = engine failure (worker => SE). No file system or network access is needed.
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
// Univer packages ship ESM without "type": "module": load their CommonJS builds in Node.
const { LocaleType, Univer, LogLevel } = require("@univerjs/core");
const { FUniver } = require("@univerjs/core/facade");
const { UniverDocsPlugin } = require("@univerjs/docs");
const { UniverFormulaEnginePlugin } = require("@univerjs/engine-formula");
const { UniverRenderEnginePlugin } = require("@univerjs/engine-render");
const { UniverSheetsPlugin } = require("@univerjs/sheets");
const { UniverSheetsFormulaPlugin, CalculationMode } = require("@univerjs/sheets-formula");
require("@univerjs/engine-formula/facade");
require("@univerjs/sheets/facade");
require("@univerjs/sheets-formula/facade");

const CELL_BOOLEAN = 3; // CellValueType.BOOLEAN
const CELL_STRING = 1; // CellValueType.STRING
const CALC_TIMEOUT_MS = 20_000;
const MAX_PASSES = 4; // first calculation + up to 3 recalculations for spill-range dependents
const NUMBER_RE = /^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$/;

function readStdin() {
  return new Promise((resolve, reject) => {
    const chunks = [];
    process.stdin.on("data", (c) => chunks.push(c));
    process.stdin.on("end", () => resolve(Buffer.concat(chunks).toString("utf8")));
    process.stdin.on("error", reject);
  });
}

/** Typed value -> Univer cell. Typed constants of the Answer sheet behave like Excel input ("42" is a number). */
function toCell(value, { parseText }) {
  if (value === null || value === undefined || value === "") return null;
  if (typeof value === "boolean") return { v: value ? 1 : 0, t: CELL_BOOLEAN };
  if (typeof value === "number") return { v: value };
  const text = String(value);
  if (text.startsWith("=")) return { f: text };
  if (parseText) {
    const trimmed = text.trim();
    if (NUMBER_RE.test(trimmed)) return { v: Number(trimmed) };
    if (/^(TRUE|FALSE)$/i.test(trimmed)) return { v: /^TRUE$/i.test(trimmed) ? 1 : 0, t: CELL_BOOLEAN };
  }
  return { v: text, t: CELL_STRING }; // data text stays text, even "00123"
}

function sheetSnapshot(id, name, rows, parseText) {
  const cellData = {};
  let maxCols = 1;
  rows.forEach((row, r) => {
    maxCols = Math.max(maxCols, row.length);
    row.forEach((value, c) => {
      const cell = toCell(value, { parseText });
      if (cell) (cellData[r] ??= {})[c] = cell;
    });
  });
  return { id, name, rowCount: Math.max(rows.length + 200, 1000), columnCount: Math.max(maxCols + 10, 26), cellData };
}

function outValue(cell) {
  if (!cell || cell.v === null || cell.v === undefined) return null;
  const v = cell.v;
  if (cell.t === CELL_BOOLEAN) return v === true || v === 1 || v === "1" || String(v).toUpperCase() === "TRUE";
  if (typeof v === "number") return Number.isFinite(v) ? v : { error: "#NUM!" };
  if (typeof v === "boolean") return v;
  const text = String(v);
  if (/^#(DIV\/0!|NAME\?|VALUE!|NUM!|N\/A|REF!|NULL!|SPILL!|CALC!|CYCLE!|ERROR!|GETTING_DATA)$/.test(text)) return { error: text };
  return text;
}

/** Brackets and quotes balanced (Univer's lexer is lenient about a missing ")" at the end). */
function balanced(formula) {
  let depth = 0;
  let inString = false;
  for (const ch of formula) {
    if (ch === '"') inString = !inString;
    else if (!inString && ch === "(") depth += 1;
    else if (!inString && ch === ")") {
      depth -= 1;
      if (depth < 0) return false;
    }
  }
  return depth === 0 && !inString;
}

async function main() {
  const job = JSON.parse(await readStdin());
  const answerName = job.answer_sheet;
  const answer = job.sheets.find((s) => s.name === answerName);
  if (!answer) throw new Error("answer sheet missing");

  const univer = new Univer({ locale: LocaleType.EN_US, logLevel: LogLevel.SILENT });
  univer.registerPlugin(UniverRenderEnginePlugin);
  univer.registerPlugin(UniverFormulaEnginePlugin);
  univer.registerPlugin(UniverDocsPlugin);
  univer.registerPlugin(UniverSheetsPlugin);
  univer.registerPlugin(UniverSheetsFormulaPlugin, { initialFormulaComputing: CalculationMode.FORCED });
  const api = FUniver.newAPI(univer);
  const formula = api.getFormula();

  // Parse check first (=> CE): a broken formula never reaches evaluation.
  const invalid = [];
  for (const [r, c] of job.formula_cells) {
    const text = answer.rows[r][c];
    let ok = typeof text === "string" && balanced(text);
    if (ok) {
      try {
        ok = formula.lexerTreeBuilder.treeBuilder(text) !== "#VALUE!";
      } catch {
        ok = false;
      }
    }
    if (!ok) invalid.push([r, c]);
  }
  if (invalid.length) {
    process.stdout.write(JSON.stringify({ invalid }));
    univer.dispose();
    return;
  }

  const sheets = {};
  const order = [];
  job.sheets.forEach((s, i) => {
    const id = `s${i}`;
    order.push(id);
    sheets[id] = sheetSnapshot(id, s.name, s.rows, s.name === answerName);
  });
  const applied = formula.onCalculationResultApplied(CALC_TIMEOUT_MS);
  const workbook = api.createWorkbook({ id: "grading", name: "grading", sheetOrder: order, sheets, styles: {} });
  await applied;

  const sheet = workbook.getSheetByName(answerName).getSheet();
  const [r1, c1, r2, c2] = job.target;
  const read = () => {
    const values = [];
    for (let r = r1; r <= r2; r += 1) {
      const row = [];
      for (let c = c1; c <= c2; c += 1) row.push(outValue(sheet.getCell(r, c)));
      values.push(row);
    }
    return values;
  };
  // A formula that reads a spill range (B2 = SUMIFS(…, A2#)) is computed in the first pass before A2 has
  // spilled, so it sees a single cell. Recalculate until the answer is stable (spills now exist in the model).
  let values = read();
  for (let pass = 1; pass < MAX_PASSES; pass += 1) {
    const again = formula.onCalculationResultApplied(CALC_TIMEOUT_MS);
    formula.executeCalculation();
    await again;
    const next = read();
    const same = JSON.stringify(next) === JSON.stringify(values);
    values = next;
    if (same) break;
  }
  process.stdout.write(JSON.stringify({ values }));
  univer.dispose();
}

main()
  .then(() => process.exit(0)) // Univer keeps timers alive: exit explicitly once the answer is written
  .catch((err) => {
    process.stderr.write(String((err && err.stack) || err));
    process.exit(2);
  });
