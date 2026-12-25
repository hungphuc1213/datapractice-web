// apps/web/src/components/SubmissionResult.tsx
// Verdict + per-test results of a finished submission. Every visible test is listed with a plain-language
// reason (grader.explain: column names / direction only). Hidden tests still count in the grade but are not
// listed at all (decision 2026-11-27); their data never reaches the browser (architecture §8).
"use client";

import clsx from "clsx";
import Link from "next/link";
import { ArrowRight, CheckCircle2, ChevronDown, ListChecks, Play, Sparkles, Stethoscope, Table2, XCircle } from "lucide-react";
import { useState } from "react";
import type {
  Diagnosis,
  ProblemType,
  SampleTest,
  Submission,
  TableData,
  TestCaseInfo,
  TestCheck,
  TestResult,
  Verdict,
} from "@/lib/api/models";
import { useI18n, type Key } from "@/lib/i18n";
import { renderHint } from "@/lib/i18n-diagnosis";
import { renderTestReason } from "@/lib/i18n-tests";
import { DataTable } from "./DataTable";

function useVerdictLabel() {
  const { t } = useI18n();
  return (v: Verdict) => t(`verdict.${v}` as Key);
}

function DiagnosisCard({ d, problemType, pyfunc = false }: { d: Diagnosis; problemType: ProblemType; pyfunc?: boolean }) {
  const { t, lang } = useI18n();
  const title = t(d.kind === "mistake" ? "res.mistakeTitle" : d.kind === "hidden" ? "res.hiddenTitle" : "res.visibleTitle");
  return (
    <div className="rounded-xl border border-amber-200 bg-amber-50/70 p-4">
      <h4 className="mb-2 flex items-center gap-2 text-sm font-semibold text-amber-800">
        <Stethoscope className="h-4 w-4" /> {title}
      </h4>
      {d.mistake && (
        <p className="mb-2 rounded-lg bg-white px-3 py-2 text-sm text-stone-800 ring-1 ring-amber-200">
          {t("res.identical")} <b><InlineMd text={d.mistake} /></b>
        </p>
      )}
      {d.hints.length > 0 && (
        <ul className="space-y-1.5 text-sm text-stone-700">
          {d.hints.map((h, i) => (
            <li key={`${h.code}-${i}`} className="flex gap-2">
              <span className="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-amber-500" />
              <span>
                <InlineMd text={renderHint(h, lang, pyfunc ? "pyfunc" : problemType)} />
              </span>
            </li>
          ))}
        </ul>
      )}
      {d.pitfalls.length > 0 && (
        <details className="mt-3 text-sm text-stone-700">
          <summary className="cursor-pointer font-medium text-amber-800">{t("res.pitfalls")}</summary>
          <ul className="mt-2 list-disc space-y-1 pl-5">
            {d.pitfalls.map((p) => (
              <li key={p}>{p}</li>
            ))}
          </ul>
        </details>
      )}
    </div>
  );
}

/** Public test data by "Test case N": Test 1 = the statement sample, then the public samples. */
export interface PublicTests {
  expected: TableData | null;
  samples: SampleTest[];
}

function publicExpected(data: PublicTests | null | undefined, n: number): TableData | null {
  if (!data) return null;
  if (n === 1) return data.expected;
  return data.samples.find((s) => s.number === n)?.expected ?? null;
}

function publicInput(data: PublicTests | null | undefined, n: number): Record<string, TableData> | null {
  return n === 1 ? null : (data?.samples.find((s) => s.number === n)?.tables ?? null);
}

/**
 * `section`: "summary" = verdict, score, diagnosis and next step (workspace Result tab); "tests" = one card per
 * visible test (workspace Test cases tab); "all" = both (submission page).
 */
export function SubmissionResult({
  sub,
  publicTests,
  problemType = "sql",
  pyfunc = false,
  onInsight,
  section = "all",
  next,
  onShowTests,
}: {
  sub: Submission;
  publicTests?: PublicTests | null;
  problemType?: ProblemType;
  pyfunc?: boolean; // python problem graded as a plain function: list/dict-flavoured hints
  onInsight?: () => void;
  section?: "summary" | "tests" | "all";
  next?: { href: string; label: string } | null;
  onShowTests?: () => void;
}) {
  const { t } = useI18n();
  const label = useVerdictLabel();
  if (sub.mode === "run") return <RunResult sub={sub} publicTests={publicTests} problemType={problemType} />;
  const verdict = sub.verdict ?? "SE";
  const ok = verdict === "AC";
  const visible = sub.tests.filter((x) => !x.hidden);
  const passed = visible.filter((x) => x.verdict === "AC").length;
  const hiddenFailed = sub.tests.some((x) => x.hidden && x.verdict !== "AC");
  const showSummary = section !== "tests";
  const showTests = section !== "summary";
  if (!showSummary) {
    return visible.length > 0 ? (
      <section className="space-y-2">
        {visible.map((test, i) => {
          const n = test.number ?? i + 1;
          return (
            <TestCard
              key={test.test_id}
              test={test}
              n={n}
              problemType={problemType}
              expected={publicExpected(publicTests, n)}
              input={publicInput(publicTests, n)}
              defaultOpen={test.verdict !== "AC"}
            />
          );
        })}
        {sub.mode === "submit" && hiddenFailed && <p className="text-xs text-stone-500">{t("res.hiddenNote")}</p>}
      </section>
    ) : null;
  }

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-baseline gap-x-4 gap-y-1">
        <h3 className={clsx("text-lg font-semibold", ok ? "text-emerald-600" : "text-rose-600")}>
          {label(verdict)}
        </h3>
        {sub.mode === "submit" && sub.score !== null && (
          <span className="text-sm text-stone-500">
            {t("res.score")} <b className="text-stone-800">{Math.floor(sub.score)}</b> / 100
          </span>
        )}
        {onShowTests && visible.length > 0 ? (
          <button onClick={onShowTests} className="inline-flex items-center gap-1 text-sm text-stone-500 underline-offset-2 hover:text-brand-700 hover:underline">
            <ListChecks className="h-3.5 w-3.5" /> {t("res.testsPassed", { passed, total: visible.length })}
          </button>
        ) : (
          <span className="text-sm text-stone-500">{t("res.testsPassed", { passed, total: visible.length })}</span>
        )}
        {sub.runtime_ms !== null && <span className="text-sm text-stone-500">{sub.runtime_ms} ms</span>}
      </div>

      {ok && sub.mode === "submit" && next && (
        <div className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-emerald-200 bg-emerald-50/70 px-4 py-3">
          <span className="flex items-center gap-2 text-sm font-semibold text-emerald-800">
            <CheckCircle2 className="h-4 w-4" /> {t("res.solvedNext")}
          </span>
          <Link
            href={next.href}
            className="inline-flex items-center gap-2 rounded-xl bg-brand-gradient px-4 py-2 text-sm font-bold text-white shadow-sm hover:brightness-110"
          >
            {next.label} <ArrowRight className="h-4 w-4" aria-hidden="true" />
          </Link>
        </div>
      )}

      {ok && onInsight && (
        <button
          onClick={onInsight}
          className="flex w-full items-center gap-3 rounded-xl border border-brand-200 bg-brand-50/60 p-3 text-left hover:bg-brand-50"
        >
          <span className="grid h-9 w-9 shrink-0 place-items-center rounded-lg bg-brand-gradient-diag text-white">
            <Sparkles className="h-4 w-4" />
          </span>
          <span className="text-sm">
            <b className="text-stone-900">{t("res.insightTitle")}</b>
            <span className="block text-stone-500">{t("res.insightBody")}</span>
          </span>
        </button>
      )}

      {sub.diagnosis && <DiagnosisCard d={sub.diagnosis} problemType={problemType} pyfunc={pyfunc} />}

      {sub.error && (
        <pre className="whitespace-pre-wrap rounded-lg border border-rose-200 bg-rose-50 px-3 py-2 font-mono text-[12.5px] text-rose-700">
          {sub.error}
        </pre>
      )}

      {showTests && visible.length > 0 && (
        <section className="space-y-2">
          <h4 className="text-xs font-semibold uppercase tracking-wider text-stone-500">{t("res.tests")}</h4>
          {visible.map((test, i) => {
            const n = test.number ?? i + 1;
            return (
              <TestCard
                key={test.test_id}
                test={test}
                n={n}
                problemType={problemType}
                expected={publicExpected(publicTests, n)}
                input={publicInput(publicTests, n)}
                defaultOpen={test.verdict !== "AC"}
              />
            );
          })}
        </section>
      )}

      {sub.mode === "submit" && verdict !== "AC" && !sub.diagnosis && hiddenFailed && (
        <p className="text-xs text-stone-500">{t("res.hiddenNote")}</p>
      )}
    </div>
  );
}

/** `code` and **bold** inside one line of author text (statement bullets, bug notes). */
function InlineMd({ text }: { text: string }) {
  const parts = text.split(/(`[^`]+`|\*\*[^*]+\*\*)/g).filter(Boolean);
  return (
    <>
      {parts.map((p, i) =>
        p.startsWith("`") ? (
          <code key={i} className="rounded bg-stone-100 px-1 py-0.5 font-mono text-[12px] text-stone-800">
            {p.slice(1, -1)}
          </code>
        ) : p.startsWith("**") ? (
          <b key={i}>{p.slice(2, -2)}</b>
        ) : (
          <span key={i}>{p}</span>
        ),
      )}
    </>
  );
}

/** What a test case checks: the statement rule in focus + the traps (known mistakes) it catches. */
function TestChecks({ checks, hidden }: { checks: TestCheck[]; hidden: boolean }) {
  const { t } = useI18n();
  const rules = checks.filter((c) => c.kind === "rule");
  const traps = checks.filter((c) => c.kind === "trap");
  if (checks.length === 0) {
    return <p className="text-sm text-stone-600">{hidden ? t("res.checksOther") : t("res.checksSample")}</p>;
  }
  return (
    <div className="space-y-1.5 text-sm text-stone-700">
      {rules.map((c) => (
        <p key={c.text}>
          <span className="font-medium text-stone-900">{t("res.ruleTitle")} </span>
          <InlineMd text={c.text} />
        </p>
      ))}
      {traps.length > 0 && (
        <div>
          <span className="font-medium text-stone-900">{t("res.catches")}</span>
          <ul className="mt-1 space-y-1">
            {traps.map((c) => (
              <li key={c.text} className="flex gap-2">
                <span className="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-amber-500" />
                <span>
                  <InlineMd text={c.text} />
                </span>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

/** Test cases of the problem, shown before the first Submit (what each one checks; no data). */
export function TestCaseList({ cases }: { cases: TestCaseInfo[] }) {
  const { t } = useI18n();
  return (
    <section className="space-y-2">
      <h4 className="text-xs font-semibold uppercase tracking-wider text-stone-500">{t("res.testCasesIntro")}</h4>
      {cases.filter((c) => !c.hidden).map((c) => (
        <div key={c.number} className="rounded-xl border border-stone-200 bg-white p-3 dark:bg-transparent">
          <div className="mb-1.5 flex flex-wrap items-center gap-x-3 gap-y-1">
            <b className="text-sm text-stone-900">{t("res.testN", { n: c.number })}</b>
            {!c.hidden && (
              <span className="inline-flex items-center gap-1 text-xs text-stone-500">
                <Table2 className="h-3.5 w-3.5" /> {t("res.sampleData")}
              </span>
            )}
          </div>
          <TestChecks checks={c.checks} hidden={c.hidden} />
        </div>
      ))}
    </section>
  );
}

/** One test case: what it checks, the verdict and why, and (sample test only) output vs expected. */
function TestCard({
  test,
  n,
  problemType,
  expected,
  input,
  defaultOpen,
}: {
  test: TestResult;
  n: number;
  problemType: ProblemType;
  expected: TableData | null | undefined;
  input: Record<string, TableData> | null;
  defaultOpen: boolean;
}) {
  const { t, lang } = useI18n();
  const label = useVerdictLabel();
  const [open, setOpen] = useState(defaultOpen);
  const ok = test.verdict === "AC";
  const checks = test.checks ?? [];
  const why = ok
    ? checks.some((c) => c.kind === "trap")
      ? t("res.passedChecks")
      : checks.length > 0
        ? t("res.passedRule")
        : t("res.passedPlain")
    : renderTestReason(test.verdict, test.reason, test.hidden, lang, problemType);
  return (
    <div
      className={clsx(
        "rounded-xl border p-3",
        ok ? "border-emerald-200 bg-emerald-50/50" : "border-rose-200 bg-rose-50/50",
      )}
    >
      <div className="flex flex-wrap items-center gap-x-3 gap-y-1">
        {ok ? <CheckCircle2 className="h-4 w-4 text-emerald-600" /> : <XCircle className="h-4 w-4 text-rose-600" />}
        <b className="text-sm text-stone-900">{t("res.testN", { n })}</b>
        <span className="inline-flex items-center gap-1 text-xs text-stone-500">
          <Table2 className="h-3.5 w-3.5" /> {n === 1 ? t("res.sampleData") : t("res.publicData")}
        </span>
        <span
          className={clsx(
            "ml-auto rounded-md px-2 py-0.5 text-xs font-semibold",
            ok ? "bg-emerald-100 text-emerald-700" : "bg-rose-100 text-rose-700",
          )}
          title={test.verdict ? label(test.verdict) : undefined}
        >
          {ok ? t("res.passedTag") : t("res.failedTag")}
          {test.verdict && !ok ? ` · ${test.verdict}` : ""}
        </span>
        {test.runtime_ms !== null && <span className="text-xs text-stone-400">{test.runtime_ms} ms</span>}
      </div>
      <div className="mt-2">
        <TestChecks checks={checks} hidden={test.hidden} />
      </div>
      <p className={clsx("mt-2 text-sm", ok ? "text-emerald-800" : "text-rose-800")}>
        <span className="font-semibold">{t("res.whyTitle")}: </span>
        <InlineMd text={why} />
      </p>
      {!test.hidden && test.output && (
        <div className="mt-2">
          <button
            onClick={() => setOpen((v) => !v)}
            className="inline-flex items-center gap-1 text-xs font-medium text-brand-700 hover:underline"
          >
            <ChevronDown className={clsx("h-3.5 w-3.5 transition-transform", open && "rotate-180")} />
            {t("res.showData")}
          </button>
          {open && (
            <div className="mt-2 space-y-4">
              <div className="grid gap-4 xl:grid-cols-2">
                <div>
                  <h5 className="mb-1.5 text-xs font-semibold uppercase tracking-wider text-stone-500">{t("res.yourOutput")}</h5>
                  <DataTable data={test.output} maxRows={50} />
                </div>
                {expected && (
                  <div>
                    <h5 className="mb-1.5 text-xs font-semibold uppercase tracking-wider text-stone-500">{t("res.expected")}</h5>
                    <DataTable data={expected} maxRows={50} />
                  </div>
                )}
              </div>
              {input && <InputTables tables={input} />}
            </div>
          )}
        </div>
      )}
    </div>
  );
}

/** Input tables of a public test (collapsed): learners can debug Test 2-3 like Test 1. */
function InputTables({ tables }: { tables: Record<string, TableData> }) {
  const { t } = useI18n();
  return (
    <details className="rounded-lg border border-stone-200 bg-white/70 px-3 py-2">
      <summary className="cursor-pointer text-xs font-semibold uppercase tracking-wider text-stone-500">
        {t("res.inputData")}
      </summary>
      <div className="mt-2 space-y-3">
        {Object.entries(tables).map(([name, data]) => (
          <div key={name}>
            <h6 className="mb-1 font-mono text-xs font-semibold text-stone-600">{name}</h6>
            <DataTable data={data} maxRows={50} />
          </div>
        ))}
      </div>
    </details>
  );
}

/** Run is not graded: show what the code returned on each public test (Test 1-3) next to the expected. */
function RunResult({
  sub,
  publicTests,
  problemType,
}: {
  sub: Submission;
  publicTests?: PublicTests | null;
  problemType?: ProblemType;
}) {
  const { t } = useI18n();
  const label = useVerdictLabel();
  const shown = sub.tests.filter((x) => !x.hidden);
  const failed = sub.verdict !== null; // only execution errors (CE/RE/TLE/MLE/SE) come back for runs
  return (
    <div className="space-y-3">
      <div className="flex flex-wrap items-baseline gap-x-4 gap-y-1">
        <h3 className={clsx("flex items-center gap-1.5 text-base font-semibold", failed ? "text-rose-600" : "text-stone-800")}>
          {!failed && <Play className="h-4 w-4 text-brand-600" />}
          {failed && sub.verdict ? label(sub.verdict) : t("res.ranSample")}
        </h3>
        {sub.runtime_ms !== null && <span className="text-sm text-stone-500">{sub.runtime_ms} ms</span>}
      </div>
      {sub.error && (
        <pre className="whitespace-pre-wrap rounded-lg border border-rose-200 bg-rose-50 px-3 py-2 font-mono text-[12.5px] text-rose-700">
          {sub.error}
        </pre>
      )}
      {shown.map((test, i) => {
        const n = test.number ?? i + 1;
        const expected = publicExpected(publicTests, n);
        const input = publicInput(publicTests, n);
        if (!test.output && !test.error) return null;
        return (
          <details key={test.test_id} open={i === 0} className="rounded-xl border border-stone-200 p-3">
            <summary className="cursor-pointer text-sm font-semibold text-stone-800">
              {t("res.testN", { n })}
              <span className="ml-2 text-xs font-normal text-stone-500">
                {n === 1 ? t("res.sampleData") : t("res.publicData")}
              </span>
            </summary>
            <div className="mt-2 space-y-3">
              {test.error && shown.length > 1 && (
                <pre className="whitespace-pre-wrap rounded-lg border border-rose-200 bg-rose-50 px-3 py-2 font-mono text-[12.5px] text-rose-700">
                  {test.error}
                </pre>
              )}
              <div className="grid gap-4 xl:grid-cols-2">
                {test.output && (
                  <div>
                    <h5 className="mb-1.5 text-xs font-semibold uppercase tracking-wider text-stone-500">{t("res.yourOutput")}</h5>
                    <DataTable data={test.output} maxRows={100} />
                  </div>
                )}
                {expected && (
                  <div>
                    <h5 className="mb-1.5 text-xs font-semibold uppercase tracking-wider text-stone-500">{t("res.expected")}</h5>
                    <DataTable data={expected} maxRows={100} />
                  </div>
                )}
              </div>
              {input && <InputTables tables={input} />}
            </div>
          </details>
        );
      })}
      {!failed && <p className="text-xs text-stone-500">{t(problemType === "excel" ? "res.runNoteExcel" : "res.runNote")}</p>}
    </div>
  );
}
