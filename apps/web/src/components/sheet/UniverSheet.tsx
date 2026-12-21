// apps/web/src/components/sheet/UniverSheet.tsx
// Excel workspace on Univer (decision 2026-11-18): a full spreadsheet UI (ribbon, formula bar, fill handle, sort,
// filter, find & replace, conditional formatting, number formats…) with read-only data sheets (Test case 1 data)
// Sorting is left out on purpose: re-ordering the data would make the preview differ from what is graded.
// and an Answer sheet where only the highlighted cells can be edited. The same Univer formula engine grades the
// answer on the server (sandboxes/excel/run.mjs), so the live preview equals the graded result.
//
// The answer sent to Run / Submit stays {"B2": "=SUMIFS(...)", ...}: it is read back from the Answer sheet after
// every edit. Loaded only in the browser (ProblemWorkspace imports this file with next/dynamic, ssr: false).
"use client";

import { useEffect, useRef, useState, type MutableRefObject } from "react";
import {
  createUniver,
  DOCS_FORMULA_BAR_EDITOR_UNIT_ID_KEY as FORMULA_BAR,
  DOCS_NORMAL_EDITOR_UNIT_ID_KEY as CELL_EDITOR,
  LocaleType,
  mergeLocales,
} from "@univerjs/presets";
import {
  deserializeRangeWithSheet,
  DocSelectionManagerService,
  IEditorService,
  IRenderManagerService,
  RefSelectionsRenderService,
  sequenceNodeType,
  UniverSheetsCorePreset,
} from "@univerjs/preset-sheets-core";
import { UniverSheetsFilterPreset } from "@univerjs/preset-sheets-filter";
import { UniverSheetsFindReplacePreset } from "@univerjs/preset-sheets-find-replace";
import { UniverSheetsConditionalFormattingPreset } from "@univerjs/preset-sheets-conditional-formatting";
import CoreEnUS from "@univerjs/preset-sheets-core/locales/en-US";
import CoreViVN from "@univerjs/preset-sheets-core/locales/vi-VN";
import FilterEnUS from "@univerjs/preset-sheets-filter/locales/en-US";
import FilterViVN from "@univerjs/preset-sheets-filter/locales/vi-VN";
import FindEnUS from "@univerjs/preset-sheets-find-replace/locales/en-US";
import FindViVN from "@univerjs/preset-sheets-find-replace/locales/vi-VN";
import CfEnUS from "@univerjs/preset-sheets-conditional-formatting/locales/en-US";
import CfViVN from "@univerjs/preset-sheets-conditional-formatting/locales/vi-VN";
import "@univerjs/preset-sheets-core/lib/index.css";
import "@univerjs/preset-sheets-filter/lib/index.css";
import "@univerjs/preset-sheets-find-replace/lib/index.css";
import "@univerjs/preset-sheets-conditional-formatting/lib/index.css";
import { Info, Lock } from "lucide-react";
import type { VisibleData } from "@/lib/api/models";
import { cellRef, colIndex, inRange, type Range } from "@/lib/sheet/a1";
import {
  ANSWER_SHEET,
  editableRanges,
  parseAnswer,
  parseTemplate,
  serializeAnswer,
  toSheetValue,
  type Answer,
  type ColumnFormat,
  type Template,
} from "@/lib/sheet/workbook";
import { useI18n } from "@/lib/i18n";
import { useTheme } from "@/lib/theme";

type Props = {
  template: string; // problem.starter (template.json)
  code: string; // answer JSON
  onChange: (code: string) => void;
  data: VisibleData | null;
  tablesSchema: Record<string, Record<string, string>>;
  flushRef: MutableRefObject<(() => Promise<void>) | null>;
  onRun: () => void;
  onSubmit: () => void;
};

type Univer = ReturnType<typeof createUniver>;
type CellData = { v?: string | number | boolean; f?: string; t?: number; s?: string };

const WORKBOOK_ID = "lydata-workbook";
const ANSWER_ID = "answer";
const CELL_STRING = 1;
const CELL_BOOLEAN = 3;
const NUMBER_RE = /^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$/;
// Structural edits are never allowed: the layout must stay the one the grader rebuilds on every test.
const BLOCKED_EVERYWHERE = new Set([
  "sheet.mutation.insert-row",
  "sheet.mutation.insert-col",
  "sheet.mutation.remove-rows",
  "sheet.mutation.remove-col",
  "sheet.mutation.move-rows",
  "sheet.mutation.move-columns",
  "sheet.mutation.move-range",
  "sheet.mutation.reorder-range",
  "sheet.mutation.insert-sheet",
  "sheet.mutation.remove-sheet",
  "sheet.mutation.copy-worksheet-end",
  "sheet.mutation.set-worksheet-name",
  "sheet.mutation.set-worksheet-order",
  "sheet.mutation.set-worksheet-hidden",
  "sheet.mutation.add-worksheet-merge",
]);
const SET_VALUES = "sheet.mutation.set-range-values";
const TOGGLE_ABSOLUTE = "formula-ui.operation.change-ref-to-absolute"; // F4
const EDIT_CELL = "sheet.operation.set-cell-edit-visible";
// Univer's own protection menus: the guard below already locks the layout, and a learner must not lock answer cells.
const HIDDEN_MENUS = Object.fromEntries(
  [
    "sheet.contextMenu.permission",
    "sheet.command.add-range-protection-from-toolbar",
    "sheet.command.add-range-protection-from-sheet-bar",
    "sheet.command.delete-worksheet-protection-from-sheet-bar",
    "sheet.command.change-sheet-protection-from-sheet-bar",
    "sheet.command.view-sheet-permission-from-sheet-bar",
  ].map((id) => [id, { hidden: true }]),
);

const STYLES = {
  hdr: { bl: 1, bg: { rgb: "#F3E8F5" }, cl: { rgb: "#4A2C55" } },
  ans: { bg: { rgb: "#FFF4D6" } },
  date: { n: { pattern: "yyyy-mm-dd" } },
  dt: { n: { pattern: "yyyy-mm-dd hh:mm" } },
};

function numFmt(fmt: ColumnFormat | undefined): { pattern: string } | undefined {
  if (!fmt) return undefined;
  const d = fmt.decimals ?? 2;
  const dec = d > 0 ? "." + "0".repeat(d) : "";
  if (fmt.format === "percent") return { pattern: `0${dec}%` };
  if (fmt.format === "number") return { pattern: `#,##0${dec}` };
  if (fmt.format === "date") return { pattern: "yyyy-mm-dd" };
  return undefined;
}

function answerCell(text: string, style?: string): CellData {
  if (text.startsWith("=")) return { f: text, s: style };
  const trimmed = text.trim();
  if (NUMBER_RE.test(trimmed)) return { v: Number(trimmed), s: style };
  if (/^(TRUE|FALSE)$/i.test(trimmed)) return { v: /^TRUE$/i.test(trimmed) ? 1 : 0, t: CELL_BOOLEAN, s: style };
  return { v: text, t: CELL_STRING, s: style };
}

/** Workbook snapshot: Answer (template + answer) first, then one read-only sheet per table (Test case 1 data). */
function buildWorkbook(id: string, tpl: Template, answer: Answer, data: VisibleData, schema: Record<string, Record<string, string>>) {
  const styles: Record<string, object> = { ...STYLES };
  const ranges = editableRanges(tpl);
  const answerCells: Record<number, Record<number, CellData>> = {};
  const put = (r: number, c: number, cell: CellData) => ((answerCells[r] ??= {})[c] = cell);
  const header = Math.max(0, (ranges[0]?.r1 ?? 1) - 1);

  // Editable cells: highlighted, with the column's number format.
  for (const rng of ranges) {
    for (let r = rng.r1; r <= rng.r2; r += 1) {
      for (let c = rng.c1; c <= rng.c2; c += 1) {
        const letters = cellRef(0, c).replace(/\d+$/, "");
        const n = numFmt(tpl.columns?.[letters]);
        const id = n ? `ans_${letters}` : "ans";
        if (n) styles[id] = { ...STYLES.ans, n };
        put(r, c, { s: id });
      }
    }
  }
  for (const [ref, value] of Object.entries(tpl.cells)) {
    const m = /^([A-Z]+)(\d+)$/.exec(ref);
    if (!m) continue;
    const r = Number(m[2]) - 1;
    const c = colIndex(m[1]);
    if (typeof value === "string") {
      put(r, c, { v: value, t: CELL_STRING, s: r === header ? "hdr" : undefined });
    } else {
      // fixed numbers (e.g. month start dates) use the column's display format
      const letters = m[1];
      const n = numFmt(tpl.columns?.[letters]);
      if (n) styles[`fmt_${letters}`] = { n };
      put(r, c, typeof value === "boolean" ? { v: value ? 1 : 0, t: CELL_BOOLEAN } : { v: value as number, s: n ? `fmt_${letters}` : undefined });
    }
  }
  for (const [ref, text] of Object.entries(answer)) {
    const m = /^([A-Z]+)(\d+)$/.exec(ref);
    if (!m) continue;
    const r = Number(m[2]) - 1;
    const c = colIndex(m[1]);
    put(r, c, answerCell(text, answerCells[r]?.[c]?.s));
  }
  const answerCols: Record<number, { w: number }> = {};
  for (const [letters, fmt] of Object.entries(tpl.columns ?? {})) if (fmt.width) answerCols[colIndex(letters)] = { w: fmt.width };

  const sheets: Record<string, object> = {
    [ANSWER_ID]: {
      id: ANSWER_ID,
      name: ANSWER_SHEET,
      rowCount: 200,
      columnCount: 26,
      defaultColumnWidth: 120,
      cellData: answerCells,
      columnData: answerCols,
      tabColor: "#974C86",
    },
  };
  const order = [ANSWER_ID];
  for (const [name, columns] of Object.entries(schema)) {
    const table = data.tables[name];
    if (!table) continue;
    const types = table.columns.map((c) => (columns[c] ?? "TEXT").toUpperCase());
    const cells: Record<number, Record<number, CellData>> = { 0: {} };
    table.columns.forEach((col, c) => (cells[0][c] = { v: col, t: CELL_STRING, s: "hdr" }));
    table.rows.forEach((row, i) => {
      const out: Record<number, CellData> = {};
      row.forEach((raw, c) => {
        const v = toSheetValue(raw, types[c]);
        if (v === null) return;
        const s = types[c] === "DATE" ? "date" : types[c] === "TIMESTAMP" ? "dt" : undefined;
        out[c] = typeof v === "boolean" ? { v: v ? 1 : 0, t: CELL_BOOLEAN } : typeof v === "number" ? { v, s } : { v, t: CELL_STRING };
      });
      cells[i + 1] = out;
    });
    sheets[name] = {
      id: name,
      name,
      rowCount: table.rows.length + 50,
      columnCount: Math.max(table.columns.length + 4, 12),
      defaultColumnWidth: 120,
      cellData: cells,
      freeze: { xSplit: 0, ySplit: 1, startRow: 1, startColumn: 0 },
    };
    order.push(name);
  }
  return { id, name: "answer", appVersion: "1.5.2", sheetOrder: order, styles, sheets };
}

/** Read the answer back from the editable cells (formulas, or typed constants). */
function readAnswer(univer: Univer, ranges: Range[]): Answer {
  const sheet = univer.univerAPI.getActiveWorkbook()?.getSheetBySheetId(ANSWER_ID);
  const out: Answer = {};
  if (!sheet) return out;
  for (const rng of ranges) {
    const range = sheet.getRange(rng.r1, rng.c1, rng.r2 - rng.r1 + 1, rng.c2 - rng.c1 + 1);
    const formulas = range.getFormulas();
    const values = range.getRawValues();
    for (let i = 0; i <= rng.r2 - rng.r1; i += 1) {
      for (let j = 0; j <= rng.c2 - rng.c1; j += 1) {
        const f = formulas[i]?.[j];
        const v = values[i]?.[j];
        const ref = cellRef(rng.r1 + i, rng.c1 + j);
        if (f) out[ref] = f;
        else if (v !== null && v !== undefined && v !== "") out[ref] = typeof v === "boolean" ? (v ? "TRUE" : "FALSE") : String(v);
      }
    }
  }
  return out;
}

/**
 * Give every sheet a selected cell, then return to Answer. Univer treats a sheet without a selection as protected:
 * typing a formula, opening a data tab for the first time and typing on showed "This range is protected".
 */
function selectFirstCells(univer: Univer) {
  const workbook = univer.univerAPI.getActiveWorkbook();
  const answer = workbook?.getSheetBySheetId(ANSWER_ID);
  if (!workbook || !answer) return;
  for (const sheet of [...workbook.getSheets().filter((s) => s.getSheetId() !== ANSWER_ID), answer]) {
    workbook.setActiveSheet(sheet);
    sheet.getRange(0, 0).activate();
  }
}

/**
 * Univer's formula tokenizer drops the spaces at the end of a formula being typed. After "=SUMIFS(A1:A31, " the cursor
 * then matches no token and picking the next range with the mouse did nothing. Put those spaces back.
 */
function keepTrailingSpaces(univer: Univer) {
  const lexer = univer.univerAPI.getFormula().lexerTreeBuilder;
  const build = lexer.sequenceNodesBuilder.bind(lexer);
  lexer.sequenceNodesBuilder = (formula) => {
    const nodes = build(formula);
    if (!nodes) return nodes;
    const body = formula.replace(/^=/, "");
    const missing = body.slice(nodes.reduce((n, node) => n + (typeof node === "string" ? node : node.token).length, 0));
    return /^ +$/.test(missing) ? [...nodes, ...missing] : nodes;
  };
}

/**
 * F4 right after a range (where the cursor is once the range was picked with the mouse): lock both corners, like Excel.
 * Univer locked only the last one (A2:$A$31), so copying the formula down shifted the range and gave wrong results.
 * Returns false when the cursor is anywhere else; Univer's own F4 handles that.
 */
function lockWholeRange(univer: Univer): boolean {
  const injector = univer.univer.__getInjector();
  const editors = injector.get(IEditorService);
  const editor = editors.getEditor(editors.getFocusId() ?? undefined);
  const cursor = injector.get(DocSelectionManagerService).getActiveTextRange()?.endOffset;
  const text = editor?.getDocumentData().body?.dataStream.replace(/\r\n$/, "");
  if (!editor || !cursor || !text?.startsWith("=")) return false;
  const m = /\$?([A-Za-z]{1,3})\$?(\d+):\$?([A-Za-z]{1,3})\$?(\d+)$/.exec(text.slice(0, cursor));
  if (!m || /^[\w$]/.test(text.slice(cursor))) return false;
  const corner = m[0].split(":")[1];
  // Excel's order: A1 → $A$1 → A$1 → $A1 → A1
  const [col, row] = /^\$.*\$/.test(corner) ? ["", "$"] : corner.startsWith("$") ? ["", ""] : corner.includes("$") ? ["$", ""] : ["$", "$"];
  const next = `${col}${m[1]}${row}${m[2]}:${col}${m[3]}${row}${m[4]}`;
  const end = m.index + next.length;
  editor.replaceText(text.slice(0, m.index) + next + text.slice(cursor), [{ startOffset: end, endOffset: end, collapsed: true }]);
  syncEditors(univer);
  return true;
}

/**
 * After F4 Univer updates only the editor that has the focus (cell or formula bar). The other one kept the old text, and
 * the next characters typed in the formula bar landed in the wrong place ("=SUM(A2:A7\r\n)+1+1+1"). Copy the text over.
 */
function syncEditors(univer: Univer) {
  const editors = univer.univer.__getInjector().get(IEditorService);
  const id = editors.getFocusId();
  if (id !== CELL_EDITOR && id !== FORMULA_BAR) return;
  const text = editors.getEditor(id)?.getDocumentData().body?.dataStream.replace(/\r\n$/, "");
  if (text?.startsWith("=")) editors.getEditor(id === CELL_EDITOR ? FORMULA_BAR : CELL_EDITOR)?.replaceText(text, false);
}

/**
 * While the next range is picked, Univer rewrites the earlier references from the coloured frames on the sheet, and the
 * frames do not know about "$": =SUMIFS($H$2:$H$31, … lost its locks. Copy them back from the formula being typed.
 * Called when a cell opens for editing: the frames do not exist yet when the workbook is created.
 */
const lockedFrames = new WeakSet<RefSelectionsRenderService>();
function keepLocks(univer: Univer) {
  const injector = univer.univer.__getInjector();
  const workbookId = univer.univerAPI.getActiveWorkbook()?.getId() ?? "";
  const frames = injector.get(IRenderManagerService).getRenderUnitById(workbookId)?.with(RefSelectionsRenderService);
  if (!frames || lockedFrames.has(frames)) return;
  lockedFrames.add(frames);
  const editors = injector.get(IEditorService);
  const lexer = univer.univerAPI.getFormula().lexerTreeBuilder;
  const read = frames.getSelectionDataWithStyle.bind(frames);
  frames.getSelectionDataWithStyle = () => {
    const selections = read();
    const text = editors.getEditor(editors.getFocusId() ?? undefined)?.getDocumentData().body?.dataStream.replace(/\r\n$/, "");
    if (!text?.startsWith("=") || !text.includes("$")) return selections;
    const open = univer.univerAPI.getActiveWorkbook()?.getActiveSheet().getSheetName();
    const refs = (lexer.sequenceNodesBuilder(text) ?? [])
      .flatMap((node) => (typeof node === "object" && node.nodeType === sequenceNodeType.REFERENCE ? [deserializeRangeWithSheet(node.token)] : []))
      .filter((ref) => (ref.sheetName || ANSWER_SHEET) === open)
      .map((ref) => ref.range);
    return selections.map((sel) => {
      const at = sel.rangeWithCoord;
      const i = refs.findIndex(
        (ref) => ref.startRow === at.startRow && ref.endRow === at.endRow && ref.startColumn === at.startColumn && ref.endColumn === at.endColumn,
      );
      if (i < 0) return sel;
      const [{ startAbsoluteRefType, endAbsoluteRefType }] = refs.splice(i, 1);
      return { ...sel, rangeWithCoord: { ...at, startAbsoluteRefType, endAbsoluteRefType } };
    });
  };
}

type CellMap = Record<string, Record<string, { v?: unknown; f?: unknown; si?: unknown; p?: unknown } | null>>;

function touchesValues(cellValue: CellMap | undefined, allowed: (r: number, c: number) => boolean): boolean {
  if (!cellValue) return true; // "clear all"
  for (const [r, cols] of Object.entries(cellValue)) {
    for (const [c, cell] of Object.entries(cols ?? {})) {
      const changesValue = cell === null || ["v", "f", "si", "p"].some((k) => cell !== undefined && k in cell);
      if (changesValue && !allowed(Number(r), Number(c))) return true;
    }
  }
  return false;
}

export default function UniverSheet({ template, code, onChange, data, tablesSchema, flushRef, onRun, onSubmit }: Props) {
  const { t, lang } = useI18n();
  const { theme } = useTheme();
  const host = useRef<HTMLDivElement>(null);
  const univerRef = useRef<Univer | null>(null);
  const lastEmitted = useRef<string | null>(null);
  const loading = useRef(false);
  const builds = useRef(0);
  const onChangeRef = useRef(onChange);
  onChangeRef.current = onChange;
  const shortcuts = useRef({ onRun, onSubmit });
  shortcuts.current = { onRun, onSubmit };
  const [locked, setLocked] = useState(false);
  const [error, setError] = useState(false);

  const tpl = parseTemplate(template);
  const ranges = editableRanges(tpl);
  const rangesKey = JSON.stringify(tpl.editable);

  // Create Univer once per language (its UI language is fixed at creation).
  useEffect(() => {
    if (!host.current) return;
    let instance: Univer;
    try {
      instance = createUniver({
        locale: lang === "vi" ? LocaleType.VI_VN : LocaleType.EN_US,
        locales: {
          [LocaleType.EN_US]: mergeLocales(CoreEnUS, FilterEnUS, FindEnUS, CfEnUS),
          [LocaleType.VI_VN]: mergeLocales(CoreViVN, FilterViVN, FindViVN, CfViVN),
        },
        darkMode: document.documentElement.classList.contains("dark"),
        presets: [
          UniverSheetsCorePreset({
            container: host.current,
            // UX review 2026-12-15: in a half-width pane the zoom slider and footer menus squeezed the sheet tabs
            // to "…swer", so the data tabs could not be found. Adding sheets is blocked anyway (guard below).
            footer: { zoomSlider: false, menus: false, addSheetButtonConfig: { show: false } },
            menu: HIDDEN_MENUS,
          }),
          UniverSheetsFilterPreset(),
          UniverSheetsFindReplacePreset(),
          UniverSheetsConditionalFormattingPreset(),
        ],
      });
    } catch {
      setError(true);
      return;
    }
    univerRef.current = instance;
    keepTrailingSpaces(instance);
    const api = instance.univerAPI;
    const ranges = editableRanges(parseTemplate(template));
    const editable = (r: number, c: number) => ranges.some((rng) => inRange(r, c, rng));
    const emit = () => {
      if (!univerRef.current || loading.current) return;
      const next = serializeAnswer(readAnswer(univerRef.current, ranges));
      if (next !== lastEmitted.current) {
        lastEmitted.current = next;
        onChangeRef.current(next);
      }
    };

    // Guard: data sheets are read-only; on Answer only the highlighted cells take values; no structural edits.
    const guard = api.addEvent(api.Event.BeforeCommandExecute, (event) => {
      if (loading.current) return;
      if (event.id === EDIT_CELL) keepLocks(instance);
      if (event.id === TOGGLE_ABSOLUTE) {
        if (lockWholeRange(instance)) event.cancel = true;
        return;
      }
      const params = (event.params ?? {}) as { subUnitId?: string; cellValue?: CellMap };
      const options = (event.options ?? {}) as { applyFormulaCalculationResult?: boolean; onlyLocal?: boolean };
      if (options.applyFormulaCalculationResult) return;
      let block = BLOCKED_EVERYWHERE.has(event.id);
      if (!block && event.id === SET_VALUES) {
        block =
          params.subUnitId === ANSWER_ID
            ? touchesValues(params.cellValue, editable)
            : touchesValues(params.cellValue, () => false);
      }
      if (block) {
        event.cancel = true;
        setLocked(true);
        window.setTimeout(() => setLocked(false), 2500);
      }
    });
    // Every value change on Answer: send the new answer up (synchronously enough for a Run click right after).
    const sync = api.addEvent(api.Event.CommandExecuted, (event) => {
      if (event.id === TOGGLE_ABSOLUTE) syncEditors(instance);
      if (loading.current || event.id !== SET_VALUES) return;
      const params = (event.params ?? {}) as { subUnitId?: string };
      const options = (event.options ?? {}) as { applyFormulaCalculationResult?: boolean };
      if (params.subUnitId !== ANSWER_ID || options.applyFormulaCalculationResult) return;
      emit();
    });
    // Run / Submit: finish the cell being edited first, then read the answer once more.
    flushRef.current = async () => {
      try {
        await api.getActiveWorkbook()?.endEditingAsync(true);
      } catch {
        // not editing
      }
      emit();
    };
    // Ctrl+Enter = Run, Ctrl+Shift+Enter = Submit (same as the code editor), captured before Univer sees them.
    const keys = (e: KeyboardEvent) => {
      if (e.key !== "Enter" || !(e.ctrlKey || e.metaKey)) return;
      e.preventDefault();
      e.stopPropagation();
      if (e.shiftKey) shortcuts.current.onSubmit();
      else shortcuts.current.onRun();
    };
    const el = host.current;
    el.addEventListener("keydown", keys, true);
    return () => {
      guard.dispose();
      sync.dispose();
      el.removeEventListener("keydown", keys, true);
      flushRef.current = null;
      instance.univer.dispose();
      univerRef.current = null;
      lastEmitted.current = null;
    };
    // template / ranges changes rebuild the workbook below, not Univer itself
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [lang]);

  useEffect(() => {
    univerRef.current?.univerAPI.toggleDarkMode(theme === "dark");
  }, [theme]);

  // (Re)build the workbook when the data arrives, the problem changes or the answer is replaced from outside
  // (Reset, "Load into editor", a past submission). Edits made in the sheet itself do not rebuild it.
  useEffect(() => {
    const instance = univerRef.current;
    if (!instance || !data) return;
    if (code === lastEmitted.current) return;
    const api = instance.univerAPI;
    loading.current = true;
    try {
      const old = api.getActiveWorkbook();
      if (old) api.disposeUnit(old.getId());
      const formula = api.getFormula();
      const applied = formula.onCalculationResultApplied(20000);
      // A new id every time: after Reset, results still being calculated for the old answer were written into the new
      // sheet and read back as typed values.
      builds.current += 1;
      api.createWorkbook(buildWorkbook(`${WORKBOOK_ID}-${builds.current}`, tpl, parseAnswer(code), data, tablesSchema));
      selectFirstCells(instance);
      lastEmitted.current = code;
      // Formulas reading a spill range (A2#) need a second pass once the spills exist (same as run.mjs).
      void applied.then(() => formula.executeCalculation()).catch(() => undefined);
    } catch {
      setError(true);
    } finally {
      loading.current = false;
    }
    // tpl is derived from template; rangesKey keeps the effect stable across renders
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [data, template, rangesKey, tablesSchema, code, lang]);

  const truncated = Object.keys(tablesSchema).some((n) => data?.tables[n]?.truncated);
  const first = ranges[0];

  return (
    <div className="flex h-full flex-col bg-white">
      <div ref={host} className="univer-host relative min-h-0 flex-1" />
      <div className="flex shrink-0 items-center gap-2 border-t border-stone-200 bg-stone-50 px-3 py-1 text-[11px] text-stone-500">
        {locked ? (
          <span className="flex items-center gap-1 font-medium text-rose-600">
            <Lock className="h-3.5 w-3.5" /> {t("sheet.locked")}
          </span>
        ) : (
          <span className="flex items-start gap-1 leading-snug">
            <Info className="mt-px h-3.5 w-3.5 shrink-0" />
            {error
              ? t("sheet.engineError")
              : !data
                ? t("sheet.loading")
                : truncated
                  ? t("sheet.truncated")
                  : t("sheet.hintUniver", { cells: tpl.editable.join(", "), first: first ? cellRef(first.r1, first.c1) : "B2" })}
          </span>
        )}
      </div>
    </div>
  );
}
