// apps/web/src/components/SubmissionResult.tsx
// Verdict + per-test results of a finished submission. Hidden tests only ever show verdict + runtime
// (the API never returns their output or error, architecture §8).
import clsx from "clsx";
import { CheckCircle2, Lock, XCircle } from "lucide-react";
import type { Submission, TableData } from "@/lib/api/models";
import { VERDICT_LABEL } from "@/lib/format";
import { DataTable } from "./DataTable";

export function SubmissionResult({ sub, expected }: { sub: Submission; expected?: TableData | null }) {
  const verdict = sub.verdict ?? "SE";
  const ok = verdict === "AC";
  const visible = sub.tests.find((t) => !t.hidden);
  const passed = sub.tests.filter((t) => t.verdict === "AC").length;

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-baseline gap-x-4 gap-y-1">
        <h3 className={clsx("text-lg font-semibold", ok ? "text-emerald-600" : "text-rose-600")}>
          {sub.mode === "run" && ok ? "Output matches the expected result" : VERDICT_LABEL[verdict]}
        </h3>
        {sub.mode === "submit" && sub.score !== null && (
          <span className="text-sm text-slate-500">
            Score <b className="text-slate-800">{Math.round(sub.score * 100) / 100}</b> / 100
          </span>
        )}
        <span className="text-sm text-slate-500">
          {passed}/{sub.tests.length} test{sub.tests.length === 1 ? "" : "s"} passed
        </span>
        {sub.runtime_ms !== null && <span className="text-sm text-slate-500">{sub.runtime_ms} ms</span>}
      </div>

      {sub.error && (
        <pre className="whitespace-pre-wrap rounded-lg border border-rose-200 bg-rose-50 px-3 py-2 font-mono text-[12.5px] text-rose-700">
          {sub.error}
        </pre>
      )}

      {sub.tests.length > 1 && (
        <div className="flex flex-wrap gap-2">
          {sub.tests.map((t, i) => (
            <span
              key={t.test_id}
              className={clsx(
                "inline-flex items-center gap-1.5 rounded-md border px-2 py-1 text-xs font-medium",
                t.verdict === "AC" ? "border-emerald-200 bg-emerald-50 text-emerald-700" : "border-rose-200 bg-rose-50 text-rose-700",
              )}
              title={VERDICT_LABEL[t.verdict]}
            >
              {t.verdict === "AC" ? <CheckCircle2 className="h-3.5 w-3.5" /> : <XCircle className="h-3.5 w-3.5" />}
              {t.hidden ? (
                <>
                  <Lock className="h-3 w-3" /> Hidden {i + 1}
                </>
              ) : (
                `Sample ${i + 1}`
              )}
              <span className="font-semibold">{t.verdict}</span>
            </span>
          ))}
        </div>
      )}

      {visible?.output && (
        <div className="grid gap-4 xl:grid-cols-2">
          <div>
            <h4 className="mb-1.5 text-xs font-semibold uppercase tracking-wider text-slate-500">Your output</h4>
            <DataTable data={visible.output} maxRows={50} />
          </div>
          {expected && (
            <div>
              <h4 className="mb-1.5 text-xs font-semibold uppercase tracking-wider text-slate-500">Expected</h4>
              <DataTable data={expected} maxRows={50} />
            </div>
          )}
        </div>
      )}

      {sub.mode === "submit" && verdict !== "AC" && sub.tests.some((t) => t.hidden && t.verdict !== "AC") && (
        <p className="text-xs text-slate-500">
          Hidden tests use different data than the sample. Check edge cases: NULLs, duplicates, ties, empty groups.
        </p>
      )}
    </div>
  );
}
